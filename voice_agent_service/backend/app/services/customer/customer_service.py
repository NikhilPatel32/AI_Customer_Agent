from app.core.exceptions import APIException
from app.repositories.customer_repository import CustomerRepository


class CustomerService:

    def __init__(self, repository: CustomerRepository):
        self.repository = repository

    def get_customer(self, customer_id: int):

        customer = self.repository.get(customer_id)

        if customer is None:
            raise APIException(status_code=404, message="Customer not found")

        return customer

    def get_customer_by_phone(
        self,
        phone: str,
    ):

        customer = self.repository.get_by_phone(phone)

        if customer is None:
            raise APIException(status_code=404, message="Customer not found")

        return customer

    def update_language(
        self,
        customer_id: int,
        language: str,
    ):

        customer = self.get_customer(customer_id)

        customer.preferred_language = language

        self.repository.db.commit()

        self.repository.db.refresh(customer)

        return customer
