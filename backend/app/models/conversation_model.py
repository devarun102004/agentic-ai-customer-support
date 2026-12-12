
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func

from app.database.database import Base


class Conversation(Base):
    __tablename__ = "conversations"

    id = Column(Integer, primary_key=True, index=True)

    conversation_id = Column(
        String(50),
        unique=True,
        index=True,
        nullable=False
    )

    customer_ref = Column(
        Integer,
        ForeignKey("customers.id"),
        nullable=False
    )

    status = Column(String(30), default="active")

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
