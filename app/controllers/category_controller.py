from fastapi import APIRouter, Depends

from app.database.connection import get_database_connection
from app.schemas.category_schema import CategoryRequest, CategoryResponse
from app.services import category_service

category_router = APIRouter(prefix="/categories", tags=["Categories"])


@category_router.post("/", response_model=CategoryResponse, status_code=201)
def create_category(category_request: CategoryRequest,
                    database_connection=Depends(get_database_connection)):
    return category_service.create_category(database_connection, category_request)


@category_router.get("/", response_model=list[CategoryResponse])
def get_all_categories(database_connection=Depends(get_database_connection)):
    return category_service.get_all_categories(database_connection)


@category_router.get("/{category_id}", response_model=CategoryResponse)
def get_category_by_id(category_id: int,
                       database_connection=Depends(get_database_connection)):
    return category_service.get_category_by_id(database_connection, category_id)


@category_router.put("/{category_id}", response_model=CategoryResponse)
def update_category(category_id: int, category_request: CategoryRequest,
                    database_connection=Depends(get_database_connection)):
    return category_service.update_category(database_connection, category_id, category_request)


@category_router.delete("/{category_id}", status_code=204)
def delete_category(category_id: int,
                    database_connection=Depends(get_database_connection)):
    category_service.delete_category(database_connection, category_id)