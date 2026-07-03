from sqlalchemy.orm import Session

from app.db.models.return_request import ReturnRequest
from .base_repository import BaseRepository


class ReturnRepository(BaseRepository[ReturnRequest]):

    def __init__(self, db: Session):
        super().__init__(db, ReturnRequest)

    def get_order_return(self, order_id: int):

        return (
            self.db.query(ReturnRequest)
            .filter(ReturnRequest.order_id == order_id)
            .first()
        )
