from fastapi import APIRouter, Depends

from app.database.connection import get_database_connection
from app.schemas.customer_schema import CustomerRequest, CustomerResponse
from app.services import customer_service

customer_router = APIRouter(prefix="/customers", tags=["Customers"])


@customer_router.post("/", response_model=CustomerResponse, status_code=201)
def create_customer(
    customer_request: CustomerRequest,
    database_connection=Depends(get_database_connection),
):
    return customer_service.create_customer(database_connection, customer_request)


@customer_router.get("/", response_model=list[CustomerResponse])
def get_all_customers(database_connection=Depends(get_database_connection)):
    return customer_service.get_all_customers(database_connection)


@customer_router.get("/{customer_id}", response_model=CustomerResponse)
def get_customer_by_id(
    customer_id: int,
    database_connection=Depends(get_database_connection),
):
    return customer_service.get_customer_by_id(database_connection, customer_id)


@customer_router.put("/{customer_id}", response_model=CustomerResponse)
def update_customer(
    customer_id: int,
    customer_request: CustomerRequest,
    database_connection=Depends(get_database_connection),
):
    return customer_service.update_customer(database_connection, customer_id, customer_request)


@customer_router.delete("/{customer_id}", status_code=204)
def delete_customer(
    customer_id: int,
    database_connection=Depends(get_database_connection),
):
    customer_service.delete_customer(database_connection, customer_id)