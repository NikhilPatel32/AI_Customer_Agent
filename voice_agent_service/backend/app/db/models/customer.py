from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Customer(Base):
    __tablename__ = "customers"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    name: Mapped[str] = mapped_column(String(100))

    phone: Mapped[str] = mapped_column(
        String(20),
        unique=True,
        index=True,
    )

    email: Mapped[str] = mapped_column(
        String(100),
        unique=True,
    )

    preferred_language: Mapped[str] = mapped_column(
        String(20),
        default="en",
    )

    orders = relationship(
        "Order",
        back_populates="customer",
        cascade="all, delete-orphan",
    )
    support_calls = relationship(
        "SupportCall",
        back_populates="customer",
        cascade="all, delete-orphan",
    )
