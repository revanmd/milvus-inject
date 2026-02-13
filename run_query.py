import argparse
import math
import pickle
from pathlib import Path
from typing import Dict, List, Tuple

from pymilvus import Collection, connections
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer
from common import (
    DEFAULT_BM25_CACHE_PATH,
    DEFAULT_COLLECTION_NAME,
    EMBEDDING_MODEL_NAME,
    tokenize,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Hybrid search query against Milvus.")
    parser.add_argument("--collection-name", type=str, default=DEFAULT_COLLECTION_NAME, help="Milvus collection name.")
    parser.add_argument("--host", type=str, default="127.0.0.1", help="Milvus host.")
    parser.add_argument("--port", type=str, default="19530", help="Milvus port.")
    parser.add_argument("--bm25-cache", type=Path, default=Path(DEFAULT_BM25_CACHE_PATH), help="Path to BM25 cache file.")
    parser.add_argument("--top-k", type=int, default=10, help="Number of results to display.")
    parser.add_argument("--vector-top-k", type=int, default=40, help="Candidate pool size from vector search.")
    parser.add_argument("--lexical-top-k", type=int, default=40, help="Candidate pool size from lexical search.")
    parser.add_argument("--alpha", type=float, default=0.6, help="Weight for dense score in hybrid fusion (0-1).")
    parser.add_argument("--device", type=str, default=None, help="Device for sentence-transformers (e.g. cuda).")
    parser.add_argument("--nprobe", type=int, default=32, help="Milvus nprobe search parameter.")
    parser.add_argument("--created-by", type=str, required=True, help="User ID performing the query.")
    parser.add_argument("--unique", action="store_true", help="Filter results to show only unique document_ids.")
    parser.add_argument("query", type=str, nargs="+", help="Query text.")
    return parser.parse_args()


def connect_milvus(host: str, port: str) -> None:
    connections.connect(alias="default", host=host, port=port)


def load_cache(cache_path: Path) -> Tuple[List[str], List[List[str]], List[Dict[str, object]]]:
    payload = pickle.loads(cache_path.read_bytes())
    doc_ids: List[str] = payload["doc_ids"]
    tokenized_corpus: List[List[str]] = payload["tokenized_corpus"]
    documents: List[Dict[str, object]] = payload["documents"]
    return doc_ids, tokenized_corpus, documents


def normalize_scores(score_map: Dict[str, float]) -> Dict[str, float]:
    if not score_map:
        return {}
    values = list(score_map.values())
    max_v = max(values)
    min_v = min(values)
    if math.isclose(max_v, min_v):
        return {k: 1.0 for k in score_map}
    scale = max_v - min_v
    return {k: (v - min_v) / scale for k, v in score_map.items()}


def hybrid_search(
    query_text: str,
    model: SentenceTransformer,
    collection: Collection,
    bm25: BM25Okapi,
    doc_ids: List[str],
    doc_lookup: Dict[str, Dict[str, object]],
    vector_top_k: int,
    lexical_top_k: int,
    alpha: float,
    nprobe: int,
    created_by: str,
    unique: bool = False,
) -> List[Dict[str, object]]:
    embedding = model.encode(
        [query_text],
        show_progress_bar=False,
        convert_to_numpy=True,
        normalize_embeddings=True,
    )[0].tolist()

    search_params = {"metric_type": "IP", "params": {"nprobe": nprobe}}
    search_results = collection.search(
        data=[embedding],
        anns_field="embedding",
        param=search_params,
        limit=vector_top_k,
        output_fields=["doc_pk"],
    )

    dense_scores: Dict[str, float] = {}
    for hit in search_results[0]:
        doc_pk = str(getattr(hit, "id", ""))
        if hasattr(hit, "entity") and hit.entity is not None:
            doc_pk = str(hit.entity.get("doc_pk") or doc_pk)
        dense_scores[doc_pk] = float(hit.score)

    tokenized_query = tokenize(query_text)
    lexical_scores_all = bm25.get_scores(tokenized_query)
    lexical_pairs = sorted(
        zip(doc_ids, lexical_scores_all),
        key=lambda item: item[1],
        reverse=True,
    )[:lexical_top_k]
    lexical_scores = {doc_id: score for doc_id, score in lexical_pairs}

    dense_norm = normalize_scores(dense_scores)
    lexical_norm = normalize_scores(lexical_scores)

    candidates = set(dense_norm.keys()) | set(lexical_norm.keys())
    fused = []
    for doc_pk in candidates:
        dense_component = dense_norm.get(doc_pk, 0.0)
        lexical_component = lexical_norm.get(doc_pk, 0.0)
        combined = alpha * dense_component + (1.0 - alpha) * lexical_component
        metadata = doc_lookup.get(doc_pk)
        if metadata is None:
            continue

        # Filter based on mode and created_by
        # Jika mode "private", hanya boleh dilihat oleh pembuatnya (created_by)
        # Jika mode "public", semua orang boleh melihat
        doc_mode = metadata.get("mode", "public")
        doc_owner = metadata.get("created_by")
        
        if doc_mode == "private" and doc_owner != created_by:
            continue

        fused.append(
            {
                "doc_pk": doc_pk,
                "score": combined,
                "dense_score": dense_component,
                "lexical_score": lexical_component,
                "document_title": metadata["document_title"],
                "chunk_title": metadata["chunk_title"],
                "document_id": metadata.get("document_id"),
                "category": metadata["category"],
                "content": metadata["content"],
                "mode": metadata["mode"],
                "created_by":metadata["created_by"]
            }
        )

    fused.sort(key=lambda item: item["score"], reverse=True)

    if unique:
        seen_doc_ids = set()
        unique_fused = []
        for item in fused:
            doc_id = item.get("document_id")
            # If document_id is missing, we treat it as unique (or could skip it)
            # Assuming we want to deduplicate based on valid document_ids
            if doc_id and doc_id in seen_doc_ids:
                continue
            
            if doc_id:
                seen_doc_ids.add(doc_id)
            unique_fused.append(item)
        return unique_fused

    return fused


def main() -> None:
    args = parse_args()
    query_text = " ".join(args.query).strip()
    if not query_text:
        raise ValueError("Query text cannot be empty.")

    doc_ids, tokenized_corpus, documents = load_cache(args.bm25_cache)
    bm25 = BM25Okapi(tokenized_corpus)
    doc_lookup = {doc["doc_pk"]: doc for doc in documents}

    model = SentenceTransformer(EMBEDDING_MODEL_NAME, device=args.device)
    connect_milvus(args.host, args.port)
    collection = Collection(args.collection_name)
    collection.load()

    results = hybrid_search(
        query_text=query_text,
        model=model,
        collection=collection,
        bm25=bm25,
        doc_ids=doc_ids,
        doc_lookup=doc_lookup,
        vector_top_k=args.vector_top_k,
        lexical_top_k=args.lexical_top_k,
        alpha=args.alpha,
        nprobe=args.nprobe,
        created_by=args.created_by,
        unique=args.unique,
    )[: args.top_k]

    print(f"Top {len(results)} results (alpha={args.alpha:.2f})")
    for rank, item in enumerate(results, start=1):
        print(f"{rank:>2}. doc_id={item['doc_pk']}  score={item['score']:.4f} "
              f"(dense={item['dense_score']:.4f}, lexical={item['lexical_score']:.4f})")
        print(f"    document_title : {item['document_title']}")
        print(f"    chunk_title    : {item['chunk_title']}")
        print(f"    category       : {item['category']}")
        print(f"    mode           : {item['mode']}")
        preview = item["content"][:200]
        print(f"    content        : {preview} {'...' if len(item['content']) > len(preview) else ''}")
        print(f"    created_by     : {item['created_by']}")
        print()


if __name__ == "__main__":
    main()


