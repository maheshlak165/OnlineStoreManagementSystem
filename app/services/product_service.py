from fastapi import HTTPException
from psycopg import errors

from app.repositories import product_repository
from app.services import category_service


def create_product(database_connection, product_request):
    # category එක නැත්නම් 404
    category_service.get_category_by_id(database_connection, product_request.category_id)
    return product_repository.create_product(database_connection, product_request)


def get_all_products(database_connection):
    return product_repository.get_all_products(database_connection)


def get_product_by_id(database_connection, product_id):
    product = product_repository.get_product_by_id(database_connection, product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


def get_products_by_category(database_connection, category_id):
    category_service.get_category_by_id(database_connection, category_id)
    return product_repository.get_products_by_category(database_connection, category_id)


def update_product(database_connection, product_id, product_request):
    category_service.get_category_by_id(database_connection, product_request.category_id)
    product = product_repository.update_product(database_connection, product_id, product_request)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


def delete_product(database_connection, product_id):
    try:
        is_deleted = product_repository.delete_product(database_connection, product_id)
    except errors.ForeignKeyViolation:     # order එකක තියෙන product
        raise HTTPException(status_code=409, detail="Product is used in orders and cannot be deleted")

    if not is_deleted:
        raise HTTPException(status_code=404, detail="Product not found")