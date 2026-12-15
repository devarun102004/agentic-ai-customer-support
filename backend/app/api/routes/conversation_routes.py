
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from uuid import uuid4

from app.database.database import SessionLocal
from app.models.customer import Customer
from app.models.conversation_model import Conversation
from app.api.schemas.conversation_schemas import (
    ConversationCreate,
    ConversationResponse,
    ConversationStatusUpdate,
    ConversationDetailsResponse
)
from app.models.message_model import Message
from app.api.schemas.message_schemas import MessageResponse


router = APIRouter()


# Database connection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# 1. Create New Conversation
@router.post(
    "/conversations",
    response_model=ConversationResponse,
    status_code=201
)
def create_conversation(
    request: ConversationCreate,
    db: Session = Depends(get_db)
):
    customer = db.query(Customer).filter(
        Customer.customer_id == request.customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    conversation = Conversation(
        conversation_id=f"CONV-{uuid4().hex[:8].upper()}",
        customer_ref=customer.id,
        status="active"
    )

    db.add(conversation)
    db.commit()
    db.refresh(conversation)

    return conversation




# 2. Get Conversation Messages with Search, Filtering and Pagination
@router.get(
    "/conversations/{conversation_id}/messages",
    response_model=list[MessageResponse]
)
def get_conversation_messages(
    conversation_id: str,
    sender: str | None = Query(default=None),
    search: str | None = Query(default=None, min_length=1),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db)
):
    conversation = db.query(Conversation).filter(
        Conversation.conversation_id == conversation_id
    ).first()

    if not conversation:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )

    query = db.query(Message).filter(
        Message.conversation_ref == conversation.id
    )

    if sender:
        if sender not in ["customer", "assistant"]:
            raise HTTPException(
                status_code=400,
                detail="Sender must be customer or assistant"
            )

        query = query.filter(Message.sender == sender)

    if search:
        query = query.filter(
            Message.content.ilike(f"%{search}%")
        )

    messages = query.order_by(
        Message.created_at.asc(),
        Message.id.asc()
    ).offset(offset).limit(limit).all()

    return messages



# 3. Get Conversation by ID
@router.get(
    "/conversations/{conversation_id}",
    response_model=ConversationResponse
)
def get_conversation(
    conversation_id: str,
    db: Session = Depends(get_db)
):
    conversation = db.query(Conversation).filter(
        Conversation.conversation_id == conversation_id
    ).first()

    if not conversation:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )

    return conversation


# 4. Get Conversations by Customer ID
@router.get(
    "/customers/{customer_id}/conversations",
    response_model=list[ConversationResponse]
)
def get_customer_conversations(
    customer_id: str,
    db: Session = Depends(get_db)
):
    customer = db.query(Customer).filter(
        Customer.customer_id == customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    conversations = db.query(Conversation).filter(
        Conversation.customer_ref == customer.id
    ).order_by(
        Conversation.id.desc()
    ).all()

    return conversations


# 5. Update Conversation Status
@router.patch(
    "/conversations/{conversation_id}/status",
    response_model=ConversationResponse
)
def update_conversation_status(
    conversation_id: str,
    request: ConversationStatusUpdate,
    db: Session = Depends(get_db)
):
    if request.status not in ["active", "closed"]:
        raise HTTPException(
            status_code=400,
            detail="Status must be active or closed"
        )

    conversation = db.query(Conversation).filter(
        Conversation.conversation_id == conversation_id
    ).first()

    if not conversation:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )

    conversation.status = request.status

    db.commit()
    db.refresh(conversation)

    return conversation



# 6. Get Conversation Details with Customer and Messages
@router.get(
    "/conversations/{conversation_id}/details",
    response_model=ConversationDetailsResponse
)
def get_conversation_details(
    conversation_id: str,
    db: Session = Depends(get_db)
):
    conversation = db.query(Conversation).filter(
        Conversation.conversation_id == conversation_id
    ).first()

    if not conversation:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )

    customer = db.query(Customer).filter(
        Customer.id == conversation.customer_ref
    ).first()

    messages = db.query(Message).filter(
        Message.conversation_ref == conversation.id
    ).order_by(
        Message.created_at.asc(),
        Message.id.asc()
    ).all()

    return {
        "conversation_id": conversation.conversation_id,
        "status": conversation.status,
        "customer": customer,
        "messages": messages
    }
