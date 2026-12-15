
from pydantic import BaseModel, ConfigDict
from datetime import datetime


class MessageCreate(BaseModel):
    conversation_id: str
    sender: str
    content: str


class MessageResponse(BaseModel):
    id: int
    conversation_ref: int
    sender: str
    content: str
    created_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)
