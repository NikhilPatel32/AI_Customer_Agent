from app.core.exceptions import APIException
from app.repositories.payment_repository import (
    PaymentRepository,
)
from app.repositories.order_repository import (
    OrderRepository,
)


class PaymentService:

    def __init__(
        self,
        payment_repo: PaymentRepository,
        order_repo: OrderRepository,
    ):

        self.payment_repo = payment_repo

        self.order_repo = order_repo

    def payment_status(
        self,
        order_number: str,
    ):

        order = self.order_repo.get_by_order_number(order_number)

        if order is None:

            raise APIException(
                404,
                "Order not found",
            )

        payment = order.payment

        if payment is None:

            raise APIException(
                404,
                "Payment not found",
            )

        return {
            "transaction_id": payment.transaction_id,
            "status": payment.payment_status,
            "method": payment.payment_method,
        }

    def report_payment_issue(
        self,
        order_number: str,
        issue: str,
    ):

        order = self.order_repo.get_by_order_number(order_number)

        if order is None:

            raise APIException(
                404,
                "Order not found",
            )

        return {
            "message": "Payment issue registered",
            "issue": issue,
            "transaction": order.payment.transaction_id,
        }

    def refund_payment(
        self,
        order_number: str,
    ):

        order = self.order_repo.get_by_order_number(order_number)

        if order is None:

            raise APIException(
                404,
                "Order not found",
            )

        payment = order.payment

        if payment.payment_status == "Refunded":

            raise APIException(
                400,
                "Already refunded",
            )

        payment.payment_status = "Refunded"

        self.payment_repo.db.commit()

        self.payment_repo.db.refresh(payment)

        return payment
