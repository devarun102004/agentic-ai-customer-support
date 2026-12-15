from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database.database import SessionLocal
from app.models.conversation_model import Conversation
from app.models.message_model import Message
from app.api.schemas.message_schemas import (
    MessageCreate,
    MessageResponse
)

router = APIRouter()


# Database connection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# 1. Create New Message
@router.post(
    "/messages",
    response_model=MessageResponse,
    status_code=201
)
def create_message(
    request: MessageCreate,
    db: Session = Depends(get_db)
):
    conversation = db.query(Conversation).filter(
        Conversation.conversation_id == request.conversation_id
    ).first()

    if not conversation:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )

    if conversation.status != "active":
        raise HTTPException(
            status_code=400,
            detail="Cannot add message to a closed conversation"
        )

    if request.sender not in ["customer", "assistant"]:
        raise HTTPException(
            status_code=400,
            detail="Sender must be customer or assistant"
        )

    message = Message(
        conversation_ref=conversation.id,
        sender=request.sender,
        content=request.content
    )

    db.add(message)
    db.commit()
    db.refresh(message)

    return message



# 2. Get Conversation Messages with Pagination
@router.get(
    "/conversations/{conversation_id}/messages",
    response_model=list[MessageResponse]
)
def get_conversation_messages(
    conversation_id: str,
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

    messages = db.query(Message).filter(
        Message.conversation_ref == conversation.id
    ).order_by(
        Message.created_at.asc(),
        Message.id.asc()
    ).offset(offset).limit(limit).all()

    return messages


# 3. Get Message by ID
@router.get(
    "/messages/{message_id}",
    response_model=MessageResponse
)
def get_message(
    message_id: int,
    db: Session = Depends(get_db)
):
    message = db.query(Message).filter(
        Message.id == message_id
    ).first()

    if not message:
        raise HTTPException(
            status_code=404,
            detail="Message not found"
        )

    return message

