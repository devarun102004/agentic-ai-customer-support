
def get_general_response(customer_message: str) -> dict:
    """
    Handle general customer support queries.
    """

    message = customer_message.strip()

    if not message:
        return {
            "agent": "general",
            "status": "error",
            "message": "Please enter your message."
        }

    text = message.lower()

    if any(word in text for word in ["hello", "hi", "hey", "hii"]):
        reply = (
            "Hello! Welcome to ShopEase support. "
            "How can I help you today?"
        )

    elif any(word in text for word in ["thank you", "thanks"]):
        reply = (
            "You're welcome! Thank you for choosing ShopEase."
        )

    elif any(word in text for word in ["payment", "paid", "transaction"]):
        reply = (
            "I can help you with payment-related questions. "
            "Please share your order ID and payment details."
        )

    else:
        reply = (
            "Thank you for contacting ShopEase support. "
            "Please provide a few more details so we can "
            "assist you better."
        )

    return {
        "agent": "general",
        "status": "success",
        "customer_message": message,
        "reply": reply
    }
