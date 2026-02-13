import csv
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, List

EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
DEFAULT_COLLECTION_NAME = "pusri_hybrid_docs"
DEFAULT_BM25_CACHE_PATH = "bm25_cache.pkl"

MAX_TITLE_LENGTH = 512
MAX_CONTENT_LENGTH = 65535
MAX_SEARCH_TEXT_LENGTH = 65535

_TOKEN_PATTERN = re.compile(r"\b\w+\b", flags=re.UNICODE)

@dataclass(frozen=True)
class Document:
    doc_pk: str
    media_id: str
    document_id: str
    chunk_id: str
    document_title: str
    chunk_title: str
    content: str
    mode: str
    category: str
    created_by: int
    search_text: str


def _coerce_str(value: object) -> str:
    if value is None:
        return ""
    return str(value)


def _coerce_int(value: object, default: int = 0) -> int:
    try:
        return int(value)
    except (ValueError, TypeError):
        return default


def _sanitize_whitespace(value: str) -> str:
    return " ".join(value.split())


def _build_doc_pk(document_id: str, chunk_id: str) -> str:
    return f"{document_id}_{chunk_id}"


def _truncate_text(value: str, max_length: int) -> str:
    if max_length <= 0:
        return ""
    if len(value) <= max_length and len(value.encode("utf-8")) <= max_length:
        return value

    encoded = value.encode("utf-8")
    if len(encoded) <= max_length:
        truncated = value[:max_length]
        while len(truncated.encode("utf-8")) > max_length:
            truncated = truncated[:-1]
        return truncated

    truncated_bytes = encoded[:max_length]
    while True:
        try:
            truncated = truncated_bytes.decode("utf-8")
            if len(truncated) > max_length:
                truncated = truncated[:max_length]
            return truncated
        except UnicodeDecodeError:
            truncated_bytes = truncated_bytes[:-1]


def parse_documents(csv_path: Path) -> List[Document]:
    documents: List[Document] = []
    with open(csv_path, mode="r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for item in reader:
            media_id = _coerce_str(item.get("media_id"))
            document_id = _coerce_str(item.get("document_id"))
            chunk_id = _coerce_str(item.get("chunk_id"))
            
            document_title = _truncate_text(_sanitize_whitespace(_coerce_str(item.get("document_title"))), MAX_TITLE_LENGTH)
            chunk_title = _truncate_text(_sanitize_whitespace(_coerce_str(item.get("chunk_title"))), MAX_TITLE_LENGTH)
            content = _truncate_text(_sanitize_whitespace(_coerce_str(item.get("content"))), MAX_CONTENT_LENGTH)
            
            mode = _coerce_str(item.get("mode"))
            category = _coerce_str(item.get("category"))
            created_by = _coerce_int(item.get("created_by"))
            
            search_parts = [document_title, chunk_title, content]
            search_text = _truncate_text(" ".join(p for p in search_parts if p), MAX_SEARCH_TEXT_LENGTH)
            
            documents.append(
                Document(
                    doc_pk=_build_doc_pk(document_id, chunk_id),
                    media_id=media_id,
                    document_id=document_id,
                    chunk_id=chunk_id,
                    document_title=document_title,
                    chunk_title=chunk_title,
                    content=content,
                    mode=mode,
                    category=category,
                    created_by=created_by,
                    search_text=search_text,
                )
            )
    return documents


def tokenize(text: str) -> List[str]:
    return _TOKEN_PATTERN.findall(text.lower())


def ensure_batch(iterable: Iterable, size: int) -> Iterable[List]:
    batch: List = []
    for item in iterable:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch


def to_serializable_documents(documents: Iterable[Document]) -> List[Dict[str, object]]:
    result: List[Dict[str, object]] = []
    for doc in documents:
        result.append(
            {
                "doc_pk": doc.doc_pk,
                "media_id": doc.media_id,
                "document_id": doc.document_id,
                "chunk_id": doc.chunk_id,
                "document_title": doc.document_title,
                "chunk_title": doc.chunk_title,
                "content": doc.content,
                "mode": doc.mode,
                "category": doc.category,
                "created_by": doc.created_by,
                "search_text": doc.search_text,
            }
        )
    return result


