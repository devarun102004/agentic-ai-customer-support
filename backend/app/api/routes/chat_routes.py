
from fastapi import APIRouter
from app.api.schemas.chat_schemas import ChatRequest, ChatResponse

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    return {
        "customer_id": request.customer_id,
        "conversation_id": request.conversation_id,
        "customer_message": request.message,
        "reply": "Thank you for contacting ShopEase support. Our AI assistant is being prepared.",
        "status": "success"
    }
