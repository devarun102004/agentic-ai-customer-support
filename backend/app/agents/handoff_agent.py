
from app.tools.ticket_tools import create_support_ticket


def get_handoff_response(
    customer_id: str,
    conversation_id: str,
    customer_message: str
) -> dict:
    """
    Forward a customer's issue to the human support team.
    """

    if not customer_id:
        return {
            "agent": "handoff",
            "status": "error",
            "reply": "Customer information is missing."
        }

    if not customer_message or not customer_message.strip():
        return {
            "agent": "handoff",
            "status": "error",
            "reply": "Please explain your issue before requesting human support."
        }

    result = create_support_ticket(
        customer_id=customer_id,
        conversation_id=conversation_id,
        subject="Customer requested human support",
        description=customer_message,
        priority="medium"
    )

    if not result["success"]:
        return {
            "agent": "handoff",
            "status": "error",
            "reply": result["message"]
        }

    return {
        "agent": "handoff",
        "status": "success",
        "ticket_id": result["ticket_id"],
        "reply": (
            "Your issue has been forwarded to our human support team. "
            f"Your support ticket ID is {result['ticket_id']}."
        )
    }
