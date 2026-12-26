from flask import Blueprint, Response, g, jsonify, request
from pydantic import ValidationError
from sqlalchemy.exc import DataError, IntegrityError, OperationalError

from src.modules.products.repositories.category_repo import SqlAlchemyCategoryRepository
from src.modules.products.schemas.category_schemas import (
    CategoryCreateRequest,
    CategoryResponse,
)
from src.modules.products.services.category_service import CategoryService

category_bp = Blueprint("categories", __name__)


@category_bp.post("", strict_slashes=False)
def create_category() -> tuple[Response, int]:
    session = g.db_session
    repository = SqlAlchemyCategoryRepository(session)
    service = CategoryService(repository=repository, session=session)

    try:
        body = request.get_json()
        category = CategoryCreateRequest.model_validate(body)
    except ValidationError as ve:
        return jsonify({"error": str(ve)}), 400

    try:
        result = service.create_category(
            category_name=category.category_name,
            category_description=category.category_description,
        )
    except IntegrityError:
        return jsonify({"error": "invalid data"}), 400
    except DataError:
        return jsonify({"error": "invalid data"}), 400
    except OperationalError:
        return jsonify({"error": "something went wrong"}), 500

    response = CategoryResponse.model_validate(result)
    return jsonify(response.model_dump(mode="json")), 201


@category_bp.get("", strict_slashes=False)
def list_categories() -> tuple[Response, int]:
    session = g.db_session
    repository = SqlAlchemyCategoryRepository(session)
    service = CategoryService(repository=repository, session=session)

    limit = request.args.get("limit", 20)
    offset = request.args.get("offset", 0)

    try:
        limit = int(limit)
        offset = int(offset)
    except ValueError:
        return ({"error": "Limit and offset must be integers."}), 400

    try:
        categories = service.list_categories(limit=limit, offset=offset)
    except ValueError as ve:
        return jsonify({"error": f"{ve!s}"}), 400

    validated = []
    for c in categories:
        validated.append(CategoryResponse.model_validate(c).model_dump(mode="json"))

    return jsonify(validated), 200
