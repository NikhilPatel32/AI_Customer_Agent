"""
Creates all tables and inserts one sample customer with an order,
payment, delivery, and product, so the agent has real data to look up
during local testing.

Run from backend/:
    python -m app.scripts.seed_db
"""
from datetime import datetime, timedelta

from app.db.base import Base
from app.db.postgres import SessionLocal, engine

import app.db.models  # noqa: F401  (registers all models on Base)
from app.db.models.customer import Customer
from app.db.models.delivery import Delivery
from app.db.models.order import Order
from app.db.models.payment import Payment
from app.db.models.product import Product


def seed():
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    try:
        existing = db.query(Customer).filter(Customer.phone == "9999999999").first()

        if existing:
            print("Database already seeded. Customer id:", existing.id)
            return

        customer = Customer(
            name="Nikhil Patel",
            phone="9999999999",
            email="nikhil@example.com",
            preferred_language="english",
        )
        db.add(customer)
        db.flush()

        order = Order(
            order_number="ORD1001",
            customer_id=customer.id,
            product_name="Wireless Headphones",
            amount=2499.0,
            status="Shipped",
            created_at=datetime.utcnow() - timedelta(days=2),
        )
        db.add(order)
        db.flush()

        db.add(
            Payment(
                order_id=order.id,
                payment_method="UPI",
                payment_status="Success",
                transaction_id="TXN10001",
            )
        )

        db.add(
            Delivery(
                order_id=order.id,
                courier_name="BlueDart",
                tracking_number="TRK55555",
                current_location="Mumbai Hub",
                status="In Transit",
                estimated_delivery=datetime.utcnow() + timedelta(days=2),
            )
        )

        db.add(
            Product(
                sku="SKU-HP-001",
                name="Wireless Headphones",
                category="Electronics",
                description="Noise cancelling wireless headphones.",
                price=2499.0,
                stock=15,
            )
        )

        db.commit()

        print(f"Seeded customer id={customer.id}, phone=9999999999, order_number={order.order_number}")

    finally:
        db.close()


if __name__ == "__main__":
    seed()
