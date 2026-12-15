
from pydantic import BaseModel, ConfigDict


class ConversationCreate(BaseModel):
    customer_id: str


class ConversationResponse(BaseModel):
    id: int
    conversation_id: str
    customer_ref: int
    status: str

    model_config = ConfigDict(from_attributes=True)


class ConversationStatusUpdate(BaseModel):
    status: str


class ConversationCustomerSummary(BaseModel):
    customer_id: str
    name: str

    model_config = ConfigDict(from_attributes=True)


class ConversationMessageSummary(BaseModel):
    sender: str
    content: str

    model_config = ConfigDict(from_attributes=True)


class ConversationDetailsResponse(BaseModel):
    conversation_id: str
    status: str
    customer: ConversationCustomerSummary
    messages: list[ConversationMessageSummary]

    model_config = ConfigDict(from_attributes=True)
