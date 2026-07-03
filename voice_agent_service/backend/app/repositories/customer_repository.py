from sqlalchemy.orm import Session

from app.db.models.customer import Customer
from .base_repository import BaseRepository


class CustomerRepository(BaseRepository[Customer]):

    def __init__(self, db: Session):
        super().__init__(db, Customer)

    def get_by_phone(self, phone: str):

        return self.db.query(Customer).filter(Customer.phone == phone).first()

    def get_by_email(self, email: str):

        return self.db.query(Customer).filter(Customer.email == email).first()
