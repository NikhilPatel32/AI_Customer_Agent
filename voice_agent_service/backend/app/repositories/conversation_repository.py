from sqlalchemy.orm import Session

from app.db.models.conversation_message import (
    ConversationMessage,
)
from .base_repository import BaseRepository


class ConversationRepository(BaseRepository[ConversationMessage]):

    def __init__(self, db: Session):
        super().__init__(
            db,
            ConversationMessage,
        )

    def get_call_messages(
        self,
        call_id: int,
    ):

        return (
            self.db.query(ConversationMessage)
            .filter(ConversationMessage.call_id == call_id)
            .order_by(ConversationMessage.created_at)
            .all()
        )
