
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session, selectinload
from sqlalchemy.exc import SQLAlchemyError
from uuid import uuid4

from app.graph.agent_workflow import run_agent_workflow

from app.database.database import SessionLocal
from app.models.customer import Customer
from app.models.conversation_model import Conversation
from app.models.message_model import Message

from app.api.schemas.chat_schemas import (
    ChatRequest,
    ChatResponse,
    CustomerChatHistoryResponse
)

router = APIRouter()


# Database Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# POST: Chat API
@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest, db: Session = Depends(get_db)):

    try:
        # 1. Find customer
        customer = db.query(Customer).filter(
            Customer.customer_id == request.customer_id
        ).first()

        if not customer:
            raise HTTPException(
                status_code=404,
                detail="Customer not found"
            )

        # 2. Find existing conversation or create new one
        if request.conversation_id:

            conversation = db.query(Conversation).filter(
                Conversation.conversation_id == request.conversation_id
            ).first()

            if not conversation:
                raise HTTPException(
                    status_code=404,
                    detail="Conversation not found"
                )

            if conversation.customer_ref != customer.id:
                raise HTTPException(
                    status_code=403,
                    detail="This conversation does not belong to this customer"
                )

            if conversation.status != "active":
                raise HTTPException(
                    status_code=400,
                    detail="Conversation is closed"
                )

        else:
            conversation = Conversation(
                conversation_id=f"CONV-{uuid4().hex[:8].upper()}",
                customer_ref=customer.id,
                status="active"
            )

            db.add(conversation)
            db.flush()

        # 3. Save customer message
        customer_message = Message(
            conversation_ref=conversation.id,
            sender="customer",
            content=request.message
        )

        db.add(customer_message)

        # 4. Execute LangGraph Agent Workflow
        workflow_result = run_agent_workflow(
            message=request.message,
            customer_id=customer.customer_id,
            conversation_id=conversation.conversation_id
        )

        # 5. Get selected agent
        selected_agent = workflow_result.get(
            "selected_agent",
            "general"
        )

        # 6. Get agent response
        agent_result = workflow_result.get("agent_result") or {}

        assistant_reply = (
            agent_result.get("reply")
            or agent_result.get("message")
            or "Sorry, I could not process your request."
        )

        # 7. Get support ticket ID, if created
        ticket_id = agent_result.get("ticket_id")

        # 8. Save assistant message
        assistant_message = Message(
            conversation_ref=conversation.id,
            sender="assistant",
            content=assistant_reply
        )

        db.add(assistant_message)

        # 9. Commit database changes
        db.commit()

        # 10. Refresh database objects
        db.refresh(conversation)
        db.refresh(customer_message)
        db.refresh(assistant_message)

        # 11. Return chat response
        return {
            "customer_id": customer.customer_id,
            "conversation_id": conversation.conversation_id,
            "customer_message": customer_message.content,
            "selected_agent": selected_agent,
            "reply": assistant_message.content,
            "ticket_id": ticket_id,
            "status": "success"
        }

    except HTTPException:
        db.rollback()
        raise

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Database error occurred while processing chat"
        )


# GET: Customer Chat History API
@router.get(
    "/customers/{customer_id}/chat-history",
    response_model=CustomerChatHistoryResponse
)
def get_customer_chat_history(
    customer_id: str,
    status: str | None = Query(default=None),
    limit: int = Query(default=10, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db)
):

    # 1. Find customer
    customer = db.query(Customer).filter(
        Customer.customer_id == customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    # 2. Validate status
    if status and status not in ["active", "closed"]:
        raise HTTPException(
            status_code=400,
            detail="Status must be active or closed"
        )

    # 3. Build conversation query
    query = (
        db.query(Conversation)
        .options(selectinload(Conversation.messages))
        .filter(Conversation.customer_ref == customer.id)
    )

    # 4. Apply status filter
    if status:
        query = query.filter(Conversation.status == status)

    # 5. Apply pagination
    conversations = (
        query
        .order_by(Conversation.id.desc())
        .offset(offset)
        .limit(limit)
        .all()
    )

    # 6. Sort messages
    for conversation in conversations:
        conversation.messages.sort(
            key=lambda message: (
                message.created_at,
                message.id
            )
        )

    # 7. Return response
    return {
        "customer_id": customer.customer_id,
        "customer_name": customer.name,
        "conversations": conversations
    }
