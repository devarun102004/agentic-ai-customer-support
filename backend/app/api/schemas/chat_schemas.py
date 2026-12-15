
from pydantic import BaseModel, ConfigDict, Field, field_validator
from datetime import datetime


class ChatRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    customer_id: str = Field(min_length=1, max_length=50)
    message: str = Field(min_length=1, max_length=5000)
    conversation_id: str | None = Field(default=None, max_length=50)

    @field_validator("message")
    @classmethod
    def validate_message(cls, value):
        if not value:
            raise ValueError("Message cannot be empty or contain only spaces")
        return value

    @field_validator("customer_id")
    @classmethod
    def validate_customer_id(cls, value):
        if not value:
            raise ValueError("Customer ID cannot be empty")
        return value

    @field_validator("conversation_id")
    @classmethod
    def validate_conversation_id(cls, value):
        if value == "":
            raise ValueError("Conversation ID cannot be empty")
        return value


class ChatResponse(BaseModel):
    customer_id: str
    conversation_id: str
    customer_message: str
    selected_agent: str
    reply: str
    ticket_id: str | None = None
    status: str


class ChatHistoryMessage(BaseModel):
    sender: str
    content: str
    created_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)


class ChatHistoryConversation(BaseModel):
    conversation_id: str
    status: str
    created_at: datetime | None = None
    messages: list[ChatHistoryMessage]

    model_config = ConfigDict(from_attributes=True)


class CustomerChatHistoryResponse(BaseModel):
    customer_id: str
    customer_name: str
    conversations: list[ChatHistoryConversation]
