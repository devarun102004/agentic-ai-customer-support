
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "sqlite:///./shopease.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


def create_database_tables():
    from app.models.customer import Customer
    from app.models.conversation_model import Conversation
    from app.models.message_model import Message
    from app.models.ticket_model import Ticket
    from app.models.knowledge_document import KnowledgeDocument

    Base.metadata.create_all(bind=engine)
