from sqlalchemy.orm import Session

from src.modules.products.models import Category
from src.modules.products.repositories.category_repo import CategoryRepository


class CategoryService:
    def __init__(self, repository: CategoryRepository, session: Session) -> None:
        self.repository = repository
        self.session = session

    def create_category(
        self, *, category_name: str, category_description: str | None = None
    ) -> Category:
        category = Category(
            category_name=category_name, category_description=category_description
        )

        try:
            self.repository.add(category)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise
        return category

    def list_categories(self, limit: int = 20, offset: int = 0) -> list[Category]:
        if limit < 1 or limit > 100:
            raise ValueError("Invalid limit: Limit must be between 1 and 100.")
        if offset < 0:
            raise ValueError("Invalid offset: Offset must be zero or greater.")
        return self.repository.list_categories(limit=limit, offset=offset)
