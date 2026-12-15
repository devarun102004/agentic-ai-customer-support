
from pydantic import BaseModel, ConfigDict, Field
from typing import Literal
from datetime import datetime


class TicketCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    customer_id: str = Field(min_length=1, max_length=50)
    conversation_id: str | None = None

    subject: str = Field(min_length=1, max_length=200)
    description: str = Field(min_length=1)

    priority: Literal["low", "medium", "high"] = "medium"


class TicketUpdate(BaseModel):
    status: Literal["open", "in_progress", "resolved"] | None = None
    priority: Literal["low", "medium", "high"] | None = None


class TicketResponse(BaseModel):
    ticket_id: str
    customer_id: str
    conversation_id: str | None
    subject: str
    description: str
    status: str
    priority: str
    created_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)
