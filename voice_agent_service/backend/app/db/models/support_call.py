from datetime import datetime

from sqlalchemy import Boolean, DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class SupportCall(Base):
    __tablename__ = "support_calls"

    id: Mapped[int] = mapped_column(primary_key=True)

    customer_id: Mapped[int] = mapped_column(ForeignKey("customers.id"))

    language: Mapped[str] = mapped_column(String(30))

    current_intent: Mapped[str] = mapped_column(
        String(100),
        default="unknown",
    )

    current_sentiment: Mapped[str] = mapped_column(
        String(30),
        default="neutral",
    )

    summary: Mapped[str] = mapped_column(
        Text,
        default="",
    )

    status: Mapped[str] = mapped_column(
        String(30),
        default="ACTIVE",
    )

    escalated: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    started_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )

    ended_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

    customer = relationship(
        "Customer",
        back_populates="support_calls",
    )

    messages = relationship(
        "ConversationMessage",
        back_populates="support_call",
        cascade="all, delete-orphan",
    )
