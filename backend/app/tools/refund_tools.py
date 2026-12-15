
# ShopEase Refund Eligibility Tool

# Temporary sample refund data
# Later, this will be connected to the actual order database.

MOCK_REFUND_ORDERS = {
    "ORD-1001": {
        "order_id": "ORD-1001",
        "payment_status": "paid",
        "delivery_status": "delivered",
        "days_since_delivery": 3
    },
    "ORD-1002": {
        "order_id": "ORD-1002",
        "payment_status": "paid",
        "delivery_status": "delivered",
        "days_since_delivery": 20
    },
    "ORD-1003": {
        "order_id": "ORD-1003",
        "payment_status": "paid",
        "delivery_status": "processing",
        "days_since_delivery": None
    }
}

REFUND_WINDOW_DAYS = 7


def check_refund_eligibility(order_id: str) -> dict:
    """
    Check whether an order is eligible for a refund.
    """

    if not order_id or not order_id.strip():
        return {
            "success": False,
            "eligible": False,
            "message": "Please provide a valid order ID."
        }

    order_id = order_id.strip().upper()

    order = MOCK_REFUND_ORDERS.get(order_id)

    if not order:
        return {
            "success": False,
            "eligible": False,
            "message": f"No order found with ID {order_id}."
        }

    if order["payment_status"] != "paid":
        return {
            "success": True,
            "eligible": False,
            "message": "This order has not been paid for."
        }

    if order["delivery_status"] != "delivered":
        return {
            "success": True,
            "eligible": False,
            "message": "Refund eligibility can be checked after delivery."
        }

    days = order["days_since_delivery"]

    if days > REFUND_WINDOW_DAYS:
        return {
            "success": True,
            "eligible": False,
            "message": "The refund window has expired."
        }

    return {
        "success": True,
        "eligible": True,
        "message": "This order is eligible for a refund.",
        "order_id": order_id,
        "days_since_delivery": days
    }
