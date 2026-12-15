
from pathlib import Path
from uuid import uuid4

from qdrant_client import QdrantClient, models


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
COLLECTION_NAME = "shopease_knowledge"

STORAGE_PATH = str(
    Path(__file__).resolve().parents[2] / "qdrant_storage"
)

client = QdrantClient(path=STORAGE_PATH)


def ensure_collection():
    if not client.collection_exists(COLLECTION_NAME):
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=models.VectorParams(
                size=client.get_embedding_size(MODEL_NAME),
                distance=models.Distance.COSINE
            )
        )


def split_into_chunks(text, chunk_size=1000, overlap=150):
    text = text.strip()

    if not text:
        return []

    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end >= len(text):
            break

        start = end - overlap

    return chunks


def add_document_chunks(document_id, title, category, chunks):
    if not chunks:
        raise ValueError("Document content cannot be empty")

    ensure_collection()

    ids = [str(uuid4()) for _ in chunks]

    vectors = [
        models.Document(
            text=chunk,
            model=MODEL_NAME
        )
        for chunk in chunks
    ]

    payload = [
        {
            "document_id": document_id,
            "title": title,
            "category": category,
            "chunk_text": chunk,
            "chunk_index": index
        }
        for index, chunk in enumerate(chunks)
    ]

    client.upload_collection(
        collection_name=COLLECTION_NAME,
        vectors=vectors,
        payload=payload,
        ids=ids
    )


def search_document_chunks(query, top_k=5, category=None):
    ensure_collection()

    query_filter = None

    if category:
        query_filter = models.Filter(
            must=[
                models.FieldCondition(
                    key="category",
                    match=models.MatchValue(value=category)
                )
            ]
        )

    response = client.query_points(
        collection_name=COLLECTION_NAME,
        query=models.Document(
            text=query,
            model=MODEL_NAME
        ),
        query_filter=query_filter,
        limit=top_k,
        with_payload=True
    )

    return response.points


def delete_document_chunks(document_id):
    ensure_collection()

    document_filter = models.Filter(
        must=[
            models.FieldCondition(
                key="document_id",
                match=models.MatchValue(value=document_id)
            )
        ]
    )

    client.delete(
        collection_name=COLLECTION_NAME,
        points_selector=models.FilterSelector(
            filter=document_filter
        )
    )
