
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from uuid import uuid4

from app.database.database import SessionLocal
from app.models.knowledge_document import KnowledgeDocument

from app.api.schemas.knowledge_schemas import (
    KnowledgeDocumentCreate,
    KnowledgeDocumentResponse,
    KnowledgeSearchRequest,
    KnowledgeSearchResponse,
    KnowledgeSearchResult
)

from app.rag.qdrant_store import (
    split_into_chunks,
    add_document_chunks,
    search_document_chunks,
    delete_document_chunks
)


router = APIRouter()


# Database Dependency
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


# POST: Add Knowledge Document
@router.post(
    "/knowledge-base/documents",
    response_model=KnowledgeDocumentResponse
)
def create_knowledge_document(
    request: KnowledgeDocumentCreate,
    db: Session = Depends(get_db)
):

    document_id = f"DOC-{uuid4().hex[:8].upper()}"
    vectors_added = False

    try:
        chunks = split_into_chunks(request.content)

        document = KnowledgeDocument(
            document_id=document_id,
            title=request.title,
            category=request.category,
            content=request.content
        )

        db.add(document)
        db.flush()

        add_document_chunks(
            document_id=document_id,
            title=request.title,
            category=request.category,
            chunks=chunks
        )

        vectors_added = True

        db.commit()
        db.refresh(document)

        return document

    except Exception as error:

        db.rollback()

        if vectors_added:
            try:
                delete_document_chunks(document_id)
            except Exception:
                pass

        if isinstance(error, HTTPException):
            raise error

        raise HTTPException(
            status_code=500,
            detail="Error while creating knowledge document"
        )


# GET: List Knowledge Documents
@router.get(
    "/knowledge-base/documents",
    response_model=list[KnowledgeDocumentResponse]
)
def get_knowledge_documents(
    category: str | None = Query(default=None),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db)
):

    try:
        query = db.query(KnowledgeDocument)

        if category:
            query = query.filter(
                KnowledgeDocument.category == category
            )

        return (
            query
            .order_by(KnowledgeDocument.id.desc())
            .offset(offset)
            .limit(limit)
            .all()
        )

    except SQLAlchemyError:
        raise HTTPException(
            status_code=500,
            detail="Error while fetching knowledge documents"
        )


# GET: Knowledge Document Details
@router.get(
    "/knowledge-base/documents/{document_id}",
    response_model=KnowledgeDocumentResponse
)
def get_knowledge_document(
    document_id: str,
    db: Session = Depends(get_db)
):

    document = db.query(KnowledgeDocument).filter(
        KnowledgeDocument.document_id == document_id
    ).first()

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Knowledge document not found"
        )

    return document


# DELETE: Knowledge Document
@router.delete("/knowledge-base/documents/{document_id}")
def remove_knowledge_document(
    document_id: str,
    db: Session = Depends(get_db)
):

    try:
        document = db.query(KnowledgeDocument).filter(
            KnowledgeDocument.document_id == document_id
        ).first()

        if not document:
            raise HTTPException(
                status_code=404,
                detail="Knowledge document not found"
            )

        delete_document_chunks(document_id)

        db.delete(document)
        db.commit()

        return {
            "message": "Knowledge document deleted successfully",
            "document_id": document_id
        }

    except HTTPException:
        db.rollback()
        raise

    except Exception:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Error while deleting knowledge document"
        )


# POST: Semantic RAG Search
@router.post(
    "/knowledge-base/search",
    response_model=KnowledgeSearchResponse
)
def search_knowledge_base(
    request: KnowledgeSearchRequest
):

    try:
        points = search_document_chunks(
            query=request.query,
            top_k=request.top_k,
            category=request.category
        )

        results = []

        for point in points:

            payload = point.payload or {}

            results.append(
                KnowledgeSearchResult(
                    document_id=payload.get("document_id", ""),
                    title=payload.get("title", ""),
                    category=payload.get("category", ""),
                    chunk_text=payload.get("chunk_text", ""),
                    chunk_index=payload.get("chunk_index", 0),
                    score=point.score
                )
            )

        context = "\n\n".join(
            [
                f"Source: {item.title}\n{item.chunk_text}"
                for item in results
            ]
        )

        return {
            "query": request.query,
            "total_results": len(results),
            "results": results,
            "context": context
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Error while searching knowledge base"
        )
