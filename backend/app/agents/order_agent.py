
from typing import Optional

from app.tools.order_tools import lookup_order


def get_order_response(
    order_id: Optional[str] = None,
    customer_message: str = ""
) -> dict:

    if not customer_message or not customer_message.strip():
        return {
            "agent": "order",
            "status": "error",
            "message": "Please provide your order-related question."
        }

    if not order_id:
        return {
            "agent": "order",
            "status": "information_required",
            "message": "Please provide your order ID so I can check your order details."
        }

    # Retrieve order details
    result = lookup_order(order_id)

    if not result["success"]:
        return {
            "agent": "order",
            "status": "not_found",
            "message": result["message"]
        }

    order = result["order"]

    reply = (
        f"Here are your order details:\n"
        f"Order ID: {order['order_id']}\n"
        f"Product: {order['product']}\n"
        f"Order Status: {order['status']}\n"
        f"Expected Delivery: {order['delivery_date']}\n"
        f"Tracking ID: {order['tracking_id'] or 'Not available yet'}"
    )

    return {
        "agent": "order",
        "status": "success",
        "order_id": order["order_id"],
        "order_details": order,
        "reply": reply
    }
