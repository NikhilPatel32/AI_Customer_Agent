from datetime import datetime

from app.core.exceptions import APIException
from app.repositories.delivery_repository import DeliveryRepository
from app.repositories.order_repository import OrderRepository


class DeliveryService:

    def __init__(
        self,
        delivery_repo: DeliveryRepository,
        order_repo: OrderRepository,
    ):
        self.delivery_repo = delivery_repo
        self.order_repo = order_repo

    def track_order(self, order_number: str):

        order = self.order_repo.get_by_order_number(order_number)

        if order is None:
            raise APIException(
                status_code=404,
                message="Order not found",
            )

        delivery = order.delivery

        if delivery is None:
            raise APIException(
                status_code=404,
                message="Delivery information unavailable",
            )

        return {
            "order_number": order.order_number,
            "status": delivery.status,
            "courier": delivery.courier_name,
            "tracking_number": delivery.tracking_number,
            "current_location": delivery.current_location,
            "estimated_delivery": delivery.estimated_delivery,
        }

    def get_estimated_delivery(
        self,
        order_number: str,
    ):
        order = self.order_repo.get_by_order_number(order_number)

        if order is None:
            raise APIException(404, "Order not found")

        if order.delivery is None:
            raise APIException(
                404,
                "Delivery information unavailable",
            )

        return order.delivery.estimated_delivery

    def report_delivery_issue(
        self,
        order_number: str,
        issue: str,
    ):

        order = self.order_repo.get_by_order_number(order_number)

        if order is None:
            raise APIException(404, "Order not found")

        return {
            "success": True,
            "issue": issue,
            "status": "Complaint Registered",
            "order_number": order_number,
        }

    def update_delivery_status(
        self,
        tracking_number: str,
        status: str,
        location: str,
    ):

        delivery = self.delivery_repo.get_tracking(tracking_number)

        if delivery is None:
            raise APIException(
                404,
                "Tracking number not found",
            )

        delivery.status = status
        delivery.current_location = location

        self.delivery_repo.db.commit()
        self.delivery_repo.db.refresh(delivery)

        return delivery

    def mark_delivered(
        self,
        tracking_number: str,
    ):

        delivery = self.delivery_repo.get_tracking(tracking_number)

        if delivery is None:
            raise APIException(404, "Tracking not found")

        delivery.status = "Delivered"
        delivery.current_location = "Delivered"

        self.delivery_repo.db.commit()
        self.delivery_repo.db.refresh(delivery)

        return delivery
