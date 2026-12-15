
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.sql import func

from app.database.database import Base


class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)

    ticket_id = Column(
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

    conversation_ref = Column(
        Integer,
        ForeignKey("conversations.id"),
        nullable=True
    )

    subject = Column(String(200), nullable=False)

    description = Column(Text, nullable=False)

    status = Column(String(30), default="open")

    priority = Column(String(20), default="medium")

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )
