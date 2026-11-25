from typing import Protocol

from sqlalchemy import select
from sqlalchemy.orm import Session

from src.modules.products.models import Product


class ProductRepository(Protocol):
    # We used it to define a protocol for product repositories
    def add(self, product: Product) -> None: ...

    def get_by_id(self, product_id: int) -> Product | None: ...

    def list_products(self, limit: int = 20, offset: int = 0) -> list[Product]: ...


class SqlAlchemyProductRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, product: Product) -> None:
        self.session.add(product)

    def get_by_id(self, product_id: int) -> Product | None:
        return self.session.get(Product, product_id)

    def list_products(self, limit: int = 20, offset: int = 0) -> list[Product]:
        query = select(Product).order_by(Product.id).limit(limit).offset(offset)
        return list(self.session.scalars(query).all())