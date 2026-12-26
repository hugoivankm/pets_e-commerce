from unittest.mock import MagicMock

import pytest
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from src.modules.products.models import Category
from src.modules.products.services import CategoryService


class FakeCategoryRepository:
    def __init__(self):
        self.categories: list[Category] = []

    def add(self, category: Category) -> None:
        self.categories.append(category)


def test_create_category_stores_category() -> None:
    repository = FakeCategoryRepository()
    session = MagicMock(spec=Session)
    service = CategoryService(repository=repository, session=session)

    category = service.create_category(
        category_name="Pet beds", category_description="Beds and cushions for pets"
    )

    assert repository.categories == [category]
    assert category.category_name == "Pet beds"
    assert category.category_description == "Beds and cushions for pets"

    session.commit.assert_called_once()
    session.rollback.assert_not_called()


def test_create_category_rolls_back_when_commit_fails() -> None:
    repository = FakeCategoryRepository()
    session = MagicMock(spec=Session)
    service = CategoryService(repository=repository, session=session)

    session.commit.side_effect = SQLAlchemyError()

    with pytest.raises(SQLAlchemyError):
        _ = service.create_category(
            category_name="Pet beds", category_description="Beds and cushions for pets"
        )

    session.commit.assert_called_once()
    session.rollback.assert_called_once()
