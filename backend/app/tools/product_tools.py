
# ShopEase Product Lookup Tool

# Temporary sample product data.
# Later, this will be connected to the product database.

MOCK_PRODUCTS = {
    "wireless headphones": {
        "product_id": "PROD-1001",
        "name": "Wireless Headphones",
        "price": 1999,
        "category": "Electronics",
        "availability": "In Stock",
        "description": "Wireless headphones with noise cancellation."
    },
    "smart watch": {
        "product_id": "PROD-1002",
        "name": "Smart Watch",
        "price": 2499,
        "category": "Electronics",
        "availability": "In Stock",
        "description": "Smart watch with fitness tracking features."
    },
    "bluetooth speaker": {
        "product_id": "PROD-1003",
        "name": "Bluetooth Speaker",
        "price": 1499,
        "category": "Electronics",
        "availability": "Out of Stock",
        "description": "Portable Bluetooth speaker with clear sound."
    }
}


def lookup_product(product_name: str) -> dict:
    """
    Retrieve product details using a product name.
    """

    if not product_name or not product_name.strip():
        return {
            "success": False,
            "message": "Please provide a product name."
        }

    search_name = product_name.strip().lower()

    product = MOCK_PRODUCTS.get(search_name)

    if not product:
        return {
            "success": False,
            "message": f"No product found with name '{product_name}'."
        }

    return {
        "success": True,
        "product": product,
        "message": "Product details retrieved successfully."
    }
