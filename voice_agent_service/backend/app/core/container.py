from sqlalchemy.orm import Session

from app.repositories.customer_repository import CustomerRepository
from app.repositories.order_repository import OrderRepository
from app.repositories.payment_repository import PaymentRepository
from app.repositories.return_repository import ReturnRepository
from app.repositories.delivery_repository import DeliveryRepository
from app.repositories.product_repository import ProductRepository

from app.services.customer.customer_service import CustomerService
from app.services.order.order_service import OrderService
from app.services.payment.payment_service import PaymentService
from app.services.returns.return_service import ReturnService
from app.services.delivery.delivery_service import DeliveryService
from app.services.product.product_service import ProductService


class ServiceContainer:

    def __init__(self, db: Session):

        self.customer_service = CustomerService(CustomerRepository(db))

        self.order_service = OrderService(OrderRepository(db))

        self.payment_service = PaymentService(PaymentRepository(db))

        self.return_service = ReturnService(ReturnRepository(db))

        self.delivery_service = DeliveryService(DeliveryRepository(db))

        self.product_service = ProductService(ProductRepository(db))
