
# ShopEase Order Lookup Tool

# Temporary sample order data
# Later, this data will come from the database.

MOCK_ORDERS = {
    "ORD-1001": {
        "order_id": "ORD-1001",
        "product": "Wireless Headphones",
        "status": "Shipped",
        "delivery_date": "2026-12-18",
        "tracking_id": "TRK-5001"
    },
    "ORD-1002": {
        "order_id": "ORD-1002",
        "product": "Smart Watch",
        "status": "Delivered",
        "delivery_date": "2026-12-12",
        "tracking_id": "TRK-5002"
    },
    "ORD-1003": {
        "order_id": "ORD-1003",
        "product": "Bluetooth Speaker",
        "status": "Processing",
        "delivery_date": "2026-12-20",
        "tracking_id": None
    }
}


def lookup_order(order_id: str) -> dict:
    """
    Retrieve order details using an order ID.
    """

    if not order_id or not order_id.strip():
        return {
            "success": False,
            "message": "Please provide a valid order ID."
        }

    order_id = order_id.strip().upper()

    order = MOCK_ORDERS.get(order_id)

    if not order:
        return {
            "success": False,
            "message": f"No order found with ID {order_id}."
        }

    return {
        "success": True,
        "order": order,
        "message": "Order details retrieved successfully."
    }
