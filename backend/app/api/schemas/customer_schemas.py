
from pydantic import BaseModel, ConfigDict, EmailStr


class CustomerCreate(BaseModel):
    name: str
    email: EmailStr
    phone: str | None = None


class CustomerResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    customer_id: str
    name: str
    email: EmailStr
    phone: str | None = None


class CustomerUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    phone: str | None = None


class CustomerConversationSummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    conversation_id: str
    status: str


class CustomerDetailsResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    customer_id: str
    name: str
    email: EmailStr
    phone: str | None = None
    conversations: list[CustomerConversationSummary]
