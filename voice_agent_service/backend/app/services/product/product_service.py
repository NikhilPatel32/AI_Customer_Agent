from app.core.exceptions import APIException
from app.repositories.product_repository import ProductRepository


class ProductService:

    def __init__(self, repository: ProductRepository):
        self.repository = repository

    def search_products(self, keyword: str):

        products = self.repository.search(keyword)

        return [
            {
                "id": p.id,
                "name": p.name,
                "category": p.category,
                "price": p.price,
                "stock": p.stock,
            }
            for p in products
        ]

    def get_product(self, product_id: int):

        product = self.repository.get(product_id)

        if product is None:
            raise APIException(
                status_code=404,
                message="Product not found",
            )

        return {
            "id": product.id,
            "sku": product.sku,
            "name": product.name,
            "category": product.category,
            "description": product.description,
            "price": product.price,
            "stock": product.stock,
            "image_url": product.image_url,
        }

    def check_stock(self, product_id: int):

        product = self.repository.get(product_id)

        if product is None:
            raise APIException(
                404,
                "Product not found",
            )

        return {
            "available": product.stock > 0,
            "stock": product.stock,
        }

    def recommend_products(self, category: str):

        products = self.repository.search(category)

        recommendations = []

        for product in products[:5]:
            recommendations.append(
                {
                    "id": product.id,
                    "name": product.name,
                    "price": product.price,
                }
            )

        return recommendations
