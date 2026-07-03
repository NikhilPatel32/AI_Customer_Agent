from sqlalchemy.orm import Session

from app.db.models.payment import Payment
from .base_repository import BaseRepository


class PaymentRepository(BaseRepository[Payment]):

    def __init__(self, db: Session):
        super().__init__(db, Payment)

    def get_by_transaction(self, txn: str):

        return self.db.query(Payment).filter(Payment.transaction_id == txn).first()
