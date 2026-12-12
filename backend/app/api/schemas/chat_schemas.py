from pydantic import BaseModel


class ChatRequest(BaseModel):
    customer_id: str
    message: str
    conversation_id: str | None = None


class ChatResponse(BaseModel):
    customer_id: str
    conversation_id: str | None = None
    customer_message: str
    reply: str
    status: str
