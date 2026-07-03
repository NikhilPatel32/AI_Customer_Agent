from datetime import datetime, timedelta

from app.core.exceptions import APIException
from app.db.models.return_request import ReturnRequest
from app.repositories.order_repository import OrderRepository
from app.repositories.return_repository import ReturnRepository

RETURN_WINDOW_DAYS = 7


class ReturnService:

    def __init__(
        self,
        return_repo: ReturnRepository,
        order_repo: OrderRepository,
    ):
        self.return_repo = return_repo
        self.order_repo = order_repo

    def is_return_eligible(
        self,
        order_number: str,
    ):

        order = self.order_repo.get_by_order_number(order_number)

        if order is None:
            raise APIException(404, "Order not found")

        if order.status != "Delivered":
            return False

        deadline = order.created_at + timedelta(days=RETURN_WINDOW_DAYS)

        return datetime.utcnow() <= deadline

    def create_return_request(
        self,
        order_number: str,
        reason: str,
    ):

        order = self.order_repo.get_by_order_number(order_number)

        if order is None:
            raise APIException(
                404,
                "Order not found",
            )

        existing = self.return_repo.get_order_return(order.id)

        if existing:
            raise APIException(
                400,
                "Return request already exists",
            )

        if not self.is_return_eligible(order_number):
            raise APIException(
                400,
                "Return window expired",
            )

        request = ReturnRequest(
            order_id=order.id,
            reason=reason,
            status="Requested",
        )

        return self.return_repo.create(request)

    def get_return_status(
        self,
        order_number: str,
    ):

        order = self.order_repo.get_by_order_number(order_number)

        if order is None:
            raise APIException(
                404,
                "Order not found",
            )

        request = self.return_repo.get_order_return(order.id)

        if request is None:
            raise APIException(
                404,
                "No return request found",
            )

        return {
            "order_number": order.order_number,
            "status": request.status,
            "reason": request.reason,
            "created_at": request.created_at,
        }

    def approve_return(
        self,
        order_number: str,
    ):

        order = self.order_repo.get_by_order_number(order_number)

        if order is None:
            raise APIException(
                404,
                "Order not found",
            )

        request = self.return_repo.get_order_return(order.id)

        if request is None:
            raise APIException(
                404,
                "Return request not found",
            )

        request.status = "Approved"

        self.return_repo.db.commit()
        self.return_repo.db.refresh(request)

        return request

    def reject_return(
        self,
        order_number: str,
        reason: str,
    ):

        order = self.order_repo.get_by_order_number(order_number)

        if order is None:
            raise APIException(
                404,
                "Order not found",
            )

        request = self.return_repo.get_order_return(order.id)

        if request is None:
            raise APIException(
                404,
                "Return request not found",
            )

        request.status = "Rejected"
        request.reason = f"{request.reason}\n\nRejection Reason: {reason}"

        self.return_repo.db.commit()
        self.return_repo.db.refresh(request)

        return request

    def pickup_completed(
        self,
        order_number: str,
    ):

        order = self.order_repo.get_by_order_number(order_number)

        if order is None:
            raise APIException(404, "Order not found")

        request = self.return_repo.get_order_return(order.id)

        if request is None:
            raise APIException(
                404,
                "Return request not found",
            )

        request.status = "Picked Up"

        self.return_repo.db.commit()
        self.return_repo.db.refresh(request)

        return request

    def refund_completed(
        self,
        order_number: str,
    ):

        order = self.order_repo.get_by_order_number(order_number)

        if order is None:
            raise APIException(404, "Order not found")

        request = self.return_repo.get_order_return(order.id)

        if request is None:
            raise APIException(
                404,
                "Return request not found",
            )

        request.status = "Refunded"

        self.return_repo.db.commit()
        self.return_repo.db.refresh(request)

        return request
