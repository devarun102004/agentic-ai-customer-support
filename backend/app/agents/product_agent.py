
from app.tools.product_tools import lookup_product


def get_product_response(
    product_name: str = "",
    customer_message: str = ""
) -> dict:

    if not customer_message or not customer_message.strip():
        return {
            "agent": "product",
            "status": "error",
            "message": "Please provide your product-related question."
        }

    if not product_name:
        return {
            "agent": "product",
            "status": "information_required",
            "message": "Please provide the product name so I can check its details."
        }

    # Retrieve product details
    result = lookup_product(product_name)

    if not result["success"]:
        return {
            "agent": "product",
            "status": "not_found",
            "message": result["message"]
        }

    product = result["product"]

    reply = (
        f"Here are the product details:\n"
        f"Product: {product['name']}\n"
        f"Price: ₹{product['price']}\n"
        f"Category: {product['category']}\n"
        f"Availability: {product['availability']}\n"
        f"Description: {product['description']}"
    )

    return {
        "agent": "product",
        "status": "success",
        "product_details": product,
        "reply": reply
    }
