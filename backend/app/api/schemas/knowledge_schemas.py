
from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime


class KnowledgeDocumentCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    title: str = Field(min_length=1, max_length=200)
    category: str = Field(min_length=1, max_length=100)
    content: str = Field(min_length=30)


class KnowledgeDocumentResponse(BaseModel):
    document_id: str
    title: str
    category: str
    content: str
    created_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)


class KnowledgeSearchRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    query: str = Field(min_length=3, max_length=1000)
    category: str | None = None
    top_k: int = Field(default=5, ge=1, le=10)


class KnowledgeSearchResult(BaseModel):
    document_id: str
    title: str
    category: str
    chunk_text: str
    chunk_index: int
    score: float


class KnowledgeSearchResponse(BaseModel):
    query: str
    total_results: int
    results: list[KnowledgeSearchResult]
    context: str
