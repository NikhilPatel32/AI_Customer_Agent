from sqlalchemy.orm import Session

from app.db.models.order import Order
from .base_repository import BaseRepository


class OrderRepository(BaseRepository[Order]):

    def __init__(self, db: Session):
        super().__init__(db, Order)

    def get_by_order_number(self, number: str):

        return self.db.query(Order).filter(Order.order_number == number).first()

    def get_customer_orders(self, customer_id: int):

        return self.db.query(Order).filter(Order.customer_id == customer_id).all()

    def get_active_orders(self):

        return self.db.query(Order).filter(Order.status != "Delivered").all()
