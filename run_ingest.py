import argparse
import pickle
import random
from pathlib import Path
from typing import List

from pymilvus import (
    Collection,
    CollectionSchema,
    DataType,
    FieldSchema,
    connections,
    utility,
)
from sentence_transformers import SentenceTransformer
from tqdm import tqdm

from common import (
    DEFAULT_BM25_CACHE_PATH,
    DEFAULT_COLLECTION_NAME,
    EMBEDDING_MODEL_NAME,
    ensure_batch,
    parse_documents,
    tokenize,
    to_serializable_documents,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Ingest documents into Milvus for hybrid search.")
    parser.add_argument("--input", type=Path, default=Path("./output_final_chunks/finalized_chunks_cleaned.csv"), help="Path to the CSV source file.")
    parser.add_argument("--collection-name", type=str, default=DEFAULT_COLLECTION_NAME, help="Milvus collection name.")
    parser.add_argument("--host", type=str, default="127.0.0.1", help="Milvus host.")
    parser.add_argument("--port", type=str, default="19530", help="Milvus port.")
    parser.add_argument("--drop-existing", action="store_true", help="Drop and recreate collection if it exists.")
    parser.add_argument("--insert-batch-size", type=int, default=128, help="Number of documents per Milvus insert.")
    parser.add_argument("--encode-batch-size", type=int, default=64, help="Batch size for embedding generation.")
    parser.add_argument("--device", type=str, default=None, help="Target device for sentence-transformers (e.g. cuda).")
    parser.add_argument("--bm25-cache", type=Path, default=Path(DEFAULT_BM25_CACHE_PATH), help="Where to store BM25 cache.")
    parser.add_argument("--normalize-embeddings", action="store_true", help="L2-normalize embeddings before insert.")
    parser.add_argument("--max-docs", type=int, default=None, help="Limit ingestion to at most this many documents (for testing).")
    parser.add_argument("--random-seed", type=int, default=42, help="Seed used when downsampling documents.")
    return parser.parse_args()


def connect_milvus(host: str, port: str) -> None:
    connections.connect(alias="default", host=host, port=port)


def create_collection(collection_name: str, dim: int, drop_existing: bool) -> Collection:
    # Define expected fields for the new schema
    fields = [
        FieldSchema(name="doc_pk", dtype=DataType.VARCHAR, is_primary=True, max_length=128),
        FieldSchema(name="media_id", dtype=DataType.VARCHAR, max_length=64),
        FieldSchema(name="document_id", dtype=DataType.VARCHAR, max_length=64),
        FieldSchema(name="chunk_id", dtype=DataType.VARCHAR, max_length=64),
        FieldSchema(name="document_title", dtype=DataType.VARCHAR, max_length=512),
        FieldSchema(name="chunk_title", dtype=DataType.VARCHAR, max_length=512),
        FieldSchema(name="content", dtype=DataType.VARCHAR, max_length=65535),
        FieldSchema(name="mode", dtype=DataType.VARCHAR, max_length=32),
        FieldSchema(name="category", dtype=DataType.VARCHAR, max_length=64),
        FieldSchema(name="created_by", dtype=DataType.INT64),
        FieldSchema(name="search_text", dtype=DataType.VARCHAR, max_length=65535),
        FieldSchema(name="embedding", dtype=DataType.FLOAT_VECTOR, dim=dim),
    ]

    if utility.has_collection(collection_name):
        if drop_existing:
            utility.drop_collection(collection_name)
        else:
            col = Collection(name=collection_name)
            # Check if existing schema matches expected schema
            existing_fields = {f.name: f.dtype for f in col.schema.fields}
            expected_fields = {f.name: f.dtype for f in fields}
            
            # Simple check: number of fields and names
            if len(existing_fields) != len(expected_fields) or existing_fields.keys() != expected_fields.keys():
                print(f"\n[ERROR] Schema mismatch detected for collection '{collection_name}'.")
                print(f"  - Existing fields count: {len(existing_fields)}")
                print(f"  - Expected fields count: {len(expected_fields)}")
                print("  The collection schema has changed. You MUST run with --drop-existing to apply the new schema.")
                print("  Example: python ingest_v2.py --drop-existing\n")
                raise RuntimeError("Schema mismatch. Use --drop-existing to recreate the collection.")
            return col

    schema = CollectionSchema(fields=fields, description="Hybrid search corpus for PT Pusri documents.")
    return Collection(name=collection_name, schema=schema)


def ensure_index(collection: Collection, total_docs: int) -> None:
    nlist = min(4096, max(1, total_docs // 8))
    index_params = {
        "index_type": "IVF_FLAT",
        "metric_type": "IP",
        "params": {"nlist": nlist},
    }
    existing_indexes = collection.indexes
    if existing_indexes:
        for index in existing_indexes:
            if index.field_name == "embedding":
                return
    collection.create_index(field_name="embedding", index_params=index_params, timeout=600)


def ingest_documents(args: argparse.Namespace) -> None:
    documents = parse_documents(args.input)
    # documents = documents[:100]
    if not documents:
        raise RuntimeError("No documents found to ingest.")

    if args.max_docs is not None and args.max_docs > 0 and args.max_docs < len(documents):
        rng = random.Random(args.random_seed)
        rng.shuffle(documents)
        documents = documents[: args.max_docs]

    model = SentenceTransformer(EMBEDDING_MODEL_NAME, device=args.device)
    connect_milvus(args.host, args.port)
    collection = create_collection(args.collection_name, dim=model.get_sentence_embedding_dimension(), drop_existing=args.drop_existing)

    encoder_batch = args.encode_batch_size
    insert_batch = args.insert_batch_size

    progress = tqdm(total=len(documents), desc="Inserting", unit="doc")
    for batch in ensure_batch(documents, insert_batch):
        texts: List[str] = [doc.search_text for doc in batch]
        embeddings = model.encode(
            texts,
            batch_size=min(len(texts), encoder_batch),
            show_progress_bar=False,
            convert_to_numpy=True,
            normalize_embeddings=args.normalize_embeddings,
        )
        if not args.normalize_embeddings:
            norms = (embeddings**2).sum(axis=1, keepdims=True) ** 0.5
            norms[norms == 0] = 1.0
            embeddings = embeddings / norms

        entities = [
            [doc.doc_pk for doc in batch],
            [doc.media_id for doc in batch],
            [doc.document_id for doc in batch],
            [doc.chunk_id for doc in batch],
            [doc.document_title for doc in batch],
            [doc.chunk_title for doc in batch],
            [doc.content for doc in batch],
            [doc.mode for doc in batch],
            [doc.category for doc in batch],
            [doc.created_by for doc in batch],
            [doc.search_text for doc in batch],
            embeddings.tolist(),
        ]
        collection.insert(entities)
        progress.update(len(batch))
    progress.close()

    collection.flush()
    ensure_index(collection, total_docs=len(documents))
    collection.load()

    tokenized_corpus = [tokenize(doc.search_text) for doc in documents]
    cache_payload = {
        "doc_ids": [doc.doc_pk for doc in documents],
        "tokenized_corpus": tokenized_corpus,
        "documents": to_serializable_documents(documents),
    }
    with args.bm25_cache.open("wb") as cache_file:
        pickle.dump(cache_payload, cache_file, protocol=pickle.HIGHEST_PROTOCOL)


def main() -> None:
    args = parse_args()
    ingest_documents(args)


if __name__ == "__main__":
    main()


