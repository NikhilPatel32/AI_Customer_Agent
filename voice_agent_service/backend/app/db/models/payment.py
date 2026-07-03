from sqlalchemy import ForeignKey
from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship
from app.db.base import Base


class Payment(Base):
    __tablename__ = "payments"

    id: Mapped[int] = mapped_column(primary_key=True)

    order_id: Mapped[int] = mapped_column(ForeignKey("orders.id"))

    payment_method: Mapped[str] = mapped_column(String(30))

    payment_status: Mapped[str] = mapped_column(String(30))

    transaction_id: Mapped[str] = mapped_column(
        String(100),
        unique=True,
    )
    order = relationship(
        "Order",
        back_populates="payment",
    )
