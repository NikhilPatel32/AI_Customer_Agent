from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class ConversationMessage(Base):

    __tablename__ = "conversation_messages"

    id: Mapped[int] = mapped_column(primary_key=True)

    call_id: Mapped[int] = mapped_column(
        ForeignKey("support_calls.id", ondelete="CASCADE"),
        index=True,
    )

    speaker: Mapped[str] = mapped_column(String(20))

    language: Mapped[str] = mapped_column(String(30))

    sentiment: Mapped[str] = mapped_column(String(30))

    message: Mapped[str] = mapped_column(Text)

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )

    support_call = relationship(
        "SupportCall",
        back_populates="messages",
    )
