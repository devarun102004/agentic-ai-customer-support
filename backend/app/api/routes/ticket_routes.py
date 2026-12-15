
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from uuid import uuid4

from app.database.database import SessionLocal
from app.models.ticket_model import Ticket
from app.models.customer import Customer
from app.models.conversation_model import Conversation

from app.api.schemas.ticket_schemas import (
    TicketCreate,
    TicketUpdate,
    TicketResponse
)


router = APIRouter()


# Database Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Helper: Format ticket response
def format_ticket(ticket, customer, conversation):
    return {
        "ticket_id": ticket.ticket_id,
        "customer_id": customer.customer_id,
        "conversation_id": (
            conversation.conversation_id if conversation else None
        ),
        "subject": ticket.subject,
        "description": ticket.description,
        "status": ticket.status,
        "priority": ticket.priority,
        "created_at": ticket.created_at
    }


# POST: Create Ticket
@router.post("/tickets", response_model=TicketResponse)
def create_ticket(
    request: TicketCreate,
    db: Session = Depends(get_db)
):
    try:
        customer = db.query(Customer).filter(
            Customer.customer_id == request.customer_id
        ).first()

        if not customer:
            raise HTTPException(
                status_code=404,
                detail="Customer not found"
            )

        conversation = None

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
                    detail="Conversation does not belong to this customer"
                )

        ticket = Ticket(
            ticket_id=f"TKT-{uuid4().hex[:8].upper()}",
            customer_ref=customer.id,
            conversation_ref=conversation.id if conversation else None,
            subject=request.subject,
            description=request.description,
            priority=request.priority,
            status="open"
        )

        db.add(ticket)
        db.commit()
        db.refresh(ticket)

        return format_ticket(ticket, customer, conversation)

    except HTTPException:
        db.rollback()
        raise

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Database error while creating ticket"
        )


# GET: List Tickets
@router.get("/tickets", response_model=list[TicketResponse])
def get_tickets(
    status: str | None = Query(default=None),
    priority: str | None = Query(default=None),
    customer_id: str | None = Query(default=None),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db)
):
    try:
        query = (
            db.query(Ticket, Customer, Conversation)
            .join(Customer, Ticket.customer_ref == Customer.id)
            .outerjoin(
                Conversation,
                Ticket.conversation_ref == Conversation.id
            )
        )

        if status:
            if status not in ["open", "in_progress", "resolved"]:
                raise HTTPException(
                    status_code=400,
                    detail="Invalid ticket status"
                )
            query = query.filter(Ticket.status == status)

        if priority:
            if priority not in ["low", "medium", "high"]:
                raise HTTPException(
                    status_code=400,
                    detail="Invalid ticket priority"
                )
            query = query.filter(Ticket.priority == priority)

        if customer_id:
            query = query.filter(
                Customer.customer_id == customer_id
            )

        results = (
            query
            .order_by(Ticket.id.desc())
            .offset(offset)
            .limit(limit)
            .all()
        )

        return [
            format_ticket(ticket, customer, conversation)
            for ticket, customer, conversation in results
        ]

    except HTTPException:
        raise

    except SQLAlchemyError:
        raise HTTPException(
            status_code=500,
            detail="Database error while fetching tickets"
        )


# GET: Ticket Details
@router.get("/tickets/{ticket_id}", response_model=TicketResponse)
def get_ticket(
    ticket_id: str,
    db: Session = Depends(get_db)
):
    try:
        result = (
            db.query(Ticket, Customer, Conversation)
            .join(Customer, Ticket.customer_ref == Customer.id)
            .outerjoin(
                Conversation,
                Ticket.conversation_ref == Conversation.id
            )
            .filter(Ticket.ticket_id == ticket_id)
            .first()
        )

        if not result:
            raise HTTPException(
                status_code=404,
                detail="Ticket not found"
            )

        ticket, customer, conversation = result

        return format_ticket(ticket, customer, conversation)

    except HTTPException:
        raise

    except SQLAlchemyError:
        raise HTTPException(
            status_code=500,
            detail="Database error while fetching ticket"
        )


# PATCH: Update Ticket
@router.patch("/tickets/{ticket_id}", response_model=TicketResponse)
def update_ticket(
    ticket_id: str,
    request: TicketUpdate,
    db: Session = Depends(get_db)
):
    try:
        ticket = db.query(Ticket).filter(
            Ticket.ticket_id == ticket_id
        ).first()

        if not ticket:
            raise HTTPException(
                status_code=404,
                detail="Ticket not found"
            )

        updates = request.model_dump(exclude_unset=True)

        if not updates:
            raise HTTPException(
                status_code=400,
                detail="At least one field is required"
            )

        for field, value in updates.items():
            if value is not None:
                setattr(ticket, field, value)

        db.commit()
        db.refresh(ticket)

        customer = db.query(Customer).filter(
            Customer.id == ticket.customer_ref
        ).first()

        conversation = None

        if ticket.conversation_ref:
            conversation = db.query(Conversation).filter(
                Conversation.id == ticket.conversation_ref
            ).first()

        return format_ticket(ticket, customer, conversation)

    except HTTPException:
        db.rollback()
        raise

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Database error while updating ticket"
        )
