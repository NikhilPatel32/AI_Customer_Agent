from sqlalchemy.orm import Session

from app.db.models.product import Product
from .base_repository import BaseRepository


class ProductRepository(BaseRepository[Product]):

    def __init__(self, db: Session):
        super().__init__(db, Product)

    def search(self, keyword: str):

        return self.db.query(Product).filter(Product.name.ilike(f"%{keyword}%")).all()
