
from typing import Optional

from app.tools.refund_tools import check_refund_eligibility


def get_refund_response(
    order_id: Optional[str] = None,
    customer_message: str = ""
) -> dict:

    if not customer_message or not customer_message.strip():
        return {
            "agent": "refund",
            "status": "error",
            "message": "Please provide your refund-related question."
        }

    if not order_id:
        return {
            "agent": "refund",
            "status": "information_required",
            "message": "Please provide your order ID so I can check refund eligibility."
        }

    # Check refund eligibility
    result = check_refund_eligibility(order_id)

    if not result["success"]:
        return {
            "agent": "refund",
            "status": "not_found",
            "message": result["message"]
        }

    return {
        "agent": "refund",
        "status": "success",
        "order_id": order_id.upper(),
        "eligible": result["eligible"],
        "reply": result["message"]
    }
