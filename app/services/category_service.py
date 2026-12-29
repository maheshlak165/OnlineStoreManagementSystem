from fastapi import HTTPException
from psycopg import errors

from app.repositories import category_repository


def create_category(database_connection, category_request):
    try:
        return category_repository.create_category(database_connection, category_request)
    except errors.UniqueViolation:     # එකම නම දෙපාරක්
        raise HTTPException(status_code=409, detail="Category name already exists")


def get_all_categories(database_connection):
    return category_repository.get_all_categories(database_connection)


def get_category_by_id(database_connection, category_id):
    category = category_repository.get_category_by_id(database_connection, category_id)
    if category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    return category


def update_category(database_connection, category_id, category_request):
    try:
        category = category_repository.update_category(
            database_connection, category_id, category_request
        )
    except errors.UniqueViolation:
        raise HTTPException(status_code=409, detail="Category name already exists")

    if category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    return category


def delete_category(database_connection, category_id):
    try:
        is_deleted = category_repository.delete_category(database_connection, category_id)
    except errors.ForeignKeyViolation:     # category එකේ products තියෙනවා
        raise HTTPException(status_code=409, detail="Category has products and cannot be deleted")

    if not is_deleted:
        raise HTTPException(status_code=404, detail="Category not found")