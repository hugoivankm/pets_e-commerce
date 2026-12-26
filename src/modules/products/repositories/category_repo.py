from typing import Protocol

from sqlalchemy import select
from sqlalchemy.orm import Session

from src.modules.products.models import Category


class CategoryRepository(Protocol):
    def add(self, category: Category) -> None: ...
    def list_categories(self, limit: int = 20, offset: int = 0) -> list[Category]: ...


class SqlAlchemyCategoryRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, category: Category) -> None:
        self.session.add(category)

    def list_categories(self, limit: int = 20, offset: int = 0) -> list[Category]:
        query = (
            select(Category)
            .order_by(Category.id)
            .limit(limit=limit)
            .offset(offset=offset)
        )
        return list(self.session.scalars(query).all())
