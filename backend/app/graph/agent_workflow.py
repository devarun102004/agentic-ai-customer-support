
import re

from typing import TypedDict, Optional

from langgraph.graph import StateGraph, START, END

from app.agents.supervisor import classify_customer_query
from app.agents.order_agent import get_order_response
from app.agents.refund_agent import get_refund_response
from app.agents.product_agent import get_product_response
from app.agents.general_agent import get_general_response
from app.agents.handoff_agent import get_handoff_response

from app.tools.product_tools import MOCK_PRODUCTS


# Workflow State
class AgentState(TypedDict):
    message: str
    order_id: Optional[str]
    product_name: Optional[str]
    customer_id: Optional[str]
    conversation_id: Optional[str]
    selected_agent: Optional[str]
    agent_result: Optional[dict]


# Extract Order ID
def extract_order_id(message: str) -> Optional[str]:

    match = re.search(
        r"\bORD-\d+\b",
        message,
        re.IGNORECASE
    )

    if match:
        return match.group(0).upper()

    return None


# Extract Product Name
def extract_product_name(message: str) -> Optional[str]:

    text = message.lower()

    for product_name in MOCK_PRODUCTS:
        if product_name in text:
            return product_name

    return None


# Supervisor Node
def supervisor_node(state: AgentState):

    message = state["message"].lower()

    handoff_keywords = [
        "human support",
        "talk to human",
        "talk to agent",
        "speak to human",
        "customer care",
        "human agent",
        "support executive"
    ]

    if any(keyword in message for keyword in handoff_keywords):
        selected_agent = "handoff"
    else:
        selected_agent = classify_customer_query(state["message"])

    return {
        "selected_agent": selected_agent,
        "order_id": extract_order_id(state["message"]),
        "product_name": extract_product_name(state["message"])
    }


# Order Agent Node
def order_node(state: AgentState):

    result = get_order_response(
        order_id=state.get("order_id"),
        customer_message=state["message"]
    )

    return {"agent_result": result}


# Refund Agent Node
def refund_node(state: AgentState):

    result = get_refund_response(
        order_id=state.get("order_id"),
        customer_message=state["message"]
    )

    return {"agent_result": result}


# Product Agent Node
def product_node(state: AgentState):

    result = get_product_response(
        product_name=state.get("product_name") or "",
        customer_message=state["message"]
    )

    return {"agent_result": result}


# General Agent Node
def general_node(state: AgentState):

    result = get_general_response(
        customer_message=state["message"]
    )

    return {"agent_result": result}


# Human Handoff Node
def handoff_node(state: AgentState):

    result = get_handoff_response(
        customer_id=state.get("customer_id") or "",
        conversation_id=state.get("conversation_id") or "",
        customer_message=state["message"]
    )

    return {"agent_result": result}


# Routing Function
def route_to_agent(state: AgentState):

    return state["selected_agent"]


# Create Workflow
workflow = StateGraph(AgentState)

workflow.add_node("supervisor", supervisor_node)
workflow.add_node("order_agent", order_node)
workflow.add_node("refund_agent", refund_node)
workflow.add_node("product_agent", product_node)
workflow.add_node("general_agent", general_node)
workflow.add_node("handoff_agent", handoff_node)

workflow.add_edge(START, "supervisor")

workflow.add_conditional_edges(
    "supervisor",
    route_to_agent,
    {
        "order": "order_agent",
        "refund": "refund_agent",
        "product": "product_agent",
        "general": "general_agent",
        "handoff": "handoff_agent"
    }
)

workflow.add_edge("order_agent", END)
workflow.add_edge("refund_agent", END)
workflow.add_edge("product_agent", END)
workflow.add_edge("general_agent", END)
workflow.add_edge("handoff_agent", END)


# Compile Workflow
agent_workflow = workflow.compile()


# Run Workflow
def run_agent_workflow(
    message: str,
    order_id: Optional[str] = None,
    product_name: Optional[str] = None,
    customer_id: Optional[str] = None,
    conversation_id: Optional[str] = None
):

    initial_state = {
        "message": message,
        "order_id": order_id,
        "product_name": product_name,
        "customer_id": customer_id,
        "conversation_id": conversation_id,
        "selected_agent": None,
        "agent_result": None
    }

    return agent_workflow.invoke(initial_state)
