
from fastapi import FastAPI
from app.api.routes.health import router as health_router
from app.api.routes.chat_routes import router as chat_router
from app.database.database import create_database_tables
from app.api.routes.customer_routes import router as customer_router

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