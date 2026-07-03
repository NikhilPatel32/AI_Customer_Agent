from sqlalchemy.orm import Session

from app.db.models.support_call import SupportCall
from .base_repository import BaseRepository


class SupportCallRepository(BaseRepository[SupportCall]):

    def __init__(self, db: Session):
        super().__init__(db, SupportCall)

    def get_escalated_calls(self):

        return self.db.query(SupportCall).filter(SupportCall.escalated.is_(True)).all()
