from datetime import datetime, timedelta

from app.core.exceptions import APIException
from app.repositories.order_repository import OrderRepository

RETURN_WINDOW_DAYS = 7


class OrderService:

    def __init__(
        self,
        repository: OrderRepository,
    ):

        self.repository = repository

    def get_order(
        self,
        order_number: str,
    ):

        order = self.repository.get_by_order_number(order_number)

        if order is None:

            raise APIException(
                status_code=404,
                message="Order not found",
            )

        return order

    def get_order_status(
        self,
        order_number: str,
    ):

        order = self.get_order(order_number)

        return {
            "order_number": order.order_number,
            "product": order.product_name,
            "status": order.status,
            "amount": order.amount,
        }

    def get_customer_orders(
        self,
        customer_id: int,
    ):

        return self.repository.get_customer_orders(customer_id)

    def is_return_eligible(
        self,
        order_number: str,
    ):

        order = self.get_order(order_number)

        if order.status != "Delivered":
            return False

        deadline = order.created_at + timedelta(days=RETURN_WINDOW_DAYS)

        return datetime.utcnow() <= deadline

    def cancel_order(
        self,
        order_number: str,
    ):

        order = self.get_order(order_number)

        if order.status in (
            "Delivered",
            "Cancelled",
        ):

            raise APIException(
                400,
                "Order cannot be cancelled",
            )

        order.status = "Cancelled"

        self.repository.db.commit()

        self.repository.db.refresh(order)

        return order
