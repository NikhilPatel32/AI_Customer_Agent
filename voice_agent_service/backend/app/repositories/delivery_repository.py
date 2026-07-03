from sqlalchemy.orm import Session

from app.db.models.delivery import Delivery
from .base_repository import BaseRepository


class DeliveryRepository(BaseRepository[Delivery]):

    def __init__(self, db: Session):
        super().__init__(db, Delivery)

    def get_tracking(self, tracking_number: str):

        return (
            self.db.query(Delivery)
            .filter(Delivery.tracking_number == tracking_number)
            .first()
        )
