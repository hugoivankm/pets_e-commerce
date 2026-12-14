from decimal import Decimal

from sqlalchemy.orm import Session

from src.modules.products.models import Product
from src.modules.products.repositories.product_repo import ProductRepository


class ProductNotFoundError(Exception):
    """Exception to convey the meaning the product specified was not found"""


class ProductService:
    def __init__(self, repository: ProductRepository, session: Session) -> None:
        self.repository = repository
        self.session = session

    def create_product(
        self, *, name: str, sku: str, category_id: int, price: Decimal
    ) -> Product:
        product = Product(name=name, sku=sku, category_id=category_id, price=price)
        try:
            self.repository.add(product)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise
        return product

    def get_product(self, product_id: int) -> Product:
        result = self.repository.get_by_id(product_id)

        if result is None:
            raise ProductNotFoundError(f"Product with id {product_id} not found")
        return result

    def list_products(self, limit: int, offset: int) -> list[Product]:
        if limit < 1 or limit > 100:
            raise ValueError("Invalid limit: Limit must be between 1 and 100.")
        if offset < 0:
            raise ValueError("Invalid offset: Offset must be zero or greater.")
        return self.repository.list_products(limit=limit, offset=offset)

    def update_product(
        self,
        product_id: int,
        *,
        name: str | None = None,
        sku: str | None = None,
        category_id: int | None = None,
        price: Decimal | None = None,
    ) -> Product:
        product = self.get_product(product_id=product_id)
        try:
            if name is not None:
                product.name = name
            if sku is not None:
                product.sku = sku
            if category_id is not None:
                product.category_id = category_id
            if price is not None:
                product.price = price

            self.session.commit()

        except Exception:
            self.session.rollback()
            raise

        return product
