from sqlalchemy import Float, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)

    sku: Mapped[str] = mapped_column(
        String(30),
        unique=True,
        index=True,
    )

    name: Mapped[str] = mapped_column(String(200))

    category: Mapped[str] = mapped_column(String(100))

    description: Mapped[str] = mapped_column(String(1000))

    price: Mapped[float] = mapped_column(Float)

    stock: Mapped[int] = mapped_column(Integer)

    image_url: Mapped[str] = mapped_column(
        String(500),
        default="",
    )
