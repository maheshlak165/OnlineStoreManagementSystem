from fastapi import HTTPException
from psycopg import errors

from app.repositories import customer_repository


def create_customer(database_connection, customer_request):
    try:
        return customer_repository.create_customer(database_connection, customer_request)
    except errors.UniqueViolation:
        raise HTTPException(status_code=409, detail="Email address already exists")


def get_all_customers(database_connection):
    return customer_repository.get_all_customers(database_connection)


def get_customer_by_id(database_connection, customer_id):
    customer = customer_repository.get_customer_by_id(database_connection, customer_id)
    if customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer


def update_customer(database_connection, customer_id, customer_request):
    try:
        customer = customer_repository.update_customer(
            database_connection, customer_id, customer_request
        )
    except errors.UniqueViolation:
        raise HTTPException(status_code=409, detail="Email address already exists")

    if customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer


def delete_customer(database_connection, customer_id):
    try:
        is_deleted = customer_repository.delete_customer(database_connection, customer_id)
    except errors.ForeignKeyViolation:
        raise HTTPException(status_code=409, detail="Customer has orders and cannot be deleted")

    if not is_deleted:
        raise HTTPException(status_code=404, detail="Customer not found")