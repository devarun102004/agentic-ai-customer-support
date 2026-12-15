
from typing import Literal, Optional

from app.agents.order_agent import get_order_response
from app.agents.refund_agent import get_refund_response
from app.agents.product_agent import get_product_response
from app.agents.general_agent import get_general_response


AgentType = Literal["order", "refund", "product", "general"]


def classify_customer_query(message: str) -> AgentType:
    """
    Identify which support agent should handle the query.
    """

    text = message.lower().strip()

    refund_keywords = [
        "refund", "return", "money back",
        "cancel", "replacement", "exchange"
    ]

    order_keywords = [
        "order", "tracking", "track",
        "delivery", "delivered", "shipment",
        "shipping", "where is my"
    ]

    product_keywords = [
        "product", "price", "features",
        "specification", "available", "stock",
        "details"
    ]

    if any(word in text for word in refund_keywords):
        return "refund"

    if any(word in text for word in order_keywords):
        return "order"

    if any(word in text for word in product_keywords):
        return "product"

    return "general"


def route_customer_query(
    message: str,
    order_id: Optional[str] = None,
    product_name: str = ""
) -> dict:
    """
    Supervisor selects and executes the appropriate agent.
    """

    if not message.strip():
        return {
            "status": "error",
            "message": "Customer message cannot be empty."
        }

    selected_agent = classify_customer_query(message)

    if selected_agent == "order":
        agent_result = get_order_response(
            order_id=order_id,
            customer_message=message
        )

    elif selected_agent == "refund":
        agent_result = get_refund_response(
            order_id=order_id,
            customer_message=message
        )

    elif selected_agent == "product":
        agent_result = get_product_response(
            product_name=product_name,
            customer_message=message
        )

    else:
        agent_result = get_general_response(
            customer_message=message
        )

    return {
        "selected_agent": selected_agent,
        "agent_result": agent_result
    }
