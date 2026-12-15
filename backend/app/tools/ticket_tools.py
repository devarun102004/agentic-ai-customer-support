
from uuid import uuid4

from app.database.database import SessionLocal
from app.models.customer import Customer
from app.models.conversation_model import Conversation
from app.models.ticket_model import Ticket


def create_support_ticket(
    customer_id: str,
    subject: str,
    description: str,
    conversation_id: str | None = None,
    priority: str = "medium"
) -> dict:
    """
    Create a support ticket for human assistance.
    """

    db = SessionLocal()

    try:
        # Find customer
        customer = db.query(Customer).filter(
            Customer.customer_id == customer_id
        ).first()

        if not customer:
            return {
                "success": False,
                "message": "Customer not found."
            }

        # Find conversation if provided
        conversation = None

        if conversation_id:
            conversation = db.query(Conversation).filter(
                Conversation.conversation_id == conversation_id
            ).first()

            if not conversation:
                return {
                    "success": False,
                    "message": "Conversation not found."
                }

            if conversation.customer_ref != customer.id:
                return {
                    "success": False,
                    "message": "Conversation does not belong to this customer."
                }

        if priority not in ["low", "medium", "high"]:
            return {
                "success": False,
                "message": "Invalid ticket priority."
            }

        # Create ticket
        ticket = Ticket(
            ticket_id=f"TKT-{uuid4().hex[:8].upper()}",
            customer_ref=customer.id,
            conversation_ref=conversation.id if conversation else None,
            subject=subject,
            description=description,
            status="open",
            priority=priority
        )

        db.add(ticket)
        db.commit()
        db.refresh(ticket)

        return {
            "success": True,
            "ticket_id": ticket.ticket_id,
            "status": ticket.status,
            "priority": ticket.priority,
            "message": "Support ticket created successfully."
        }

    except Exception:
        db.rollback()
        return {
            "success": False,
            "message": "Unable to create support ticket."
        }

    finally:
        db.close()
