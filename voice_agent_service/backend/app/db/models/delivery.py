from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Delivery(Base):
    __tablename__ = "deliveries"

    id: Mapped[int] = mapped_column(primary_key=True)

    order_id: Mapped[int] = mapped_column(
        ForeignKey("orders.id"),
        unique=True,
    )

    courier_name: Mapped[str] = mapped_column(String(100))

    tracking_number: Mapped[str] = mapped_column(
        String(100),
        unique=True,
    )

    current_location: Mapped[str] = mapped_column(
        String(150),
    )

    status: Mapped[str] = mapped_column(
        String(50),
    )

    estimated_delivery: Mapped[datetime] = mapped_column(
        DateTime,
    )

    order = relationship("Order")
