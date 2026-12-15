
from fastapi import FastAPI
from app.api.routes.health import router as health_router
from app.api.routes.chat_routes import router as chat_router
from app.database.database import create_database_tables
from app.api.routes.customer_routes import router as customer_router
from app.api.routes.conversation_routes import router as conversation_router
from app.api.routes.message_routes import router as message_router
from app.api.routes.ticket_routes import router as ticket_router
from app.api.routes.knowledge_routes import router as knowledge_router

app = FastAPI(
    title="ShopEase AI Customer Support",
    description="Agentic AI Customer Support Platform API",
    version="1.0.0"
)

create_database_tables()

@app.get("/")
def home():
    return {
        "message": "Welcome to ShopEase AI Customer Support API",
        "status": "running"
    }


app.include_router(health_router)
app.include_router(chat_router)
app.include_router(customer_router)
app.include_router(conversation_router)
app.include_router(message_router)
app.include_router(ticket_router)
app.include_router(knowledge_router)