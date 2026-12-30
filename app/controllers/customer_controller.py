from fastapi import APIRouter, Depends, HTTPException
from psycopg import errors

from app.database.connection import get_database_connection
from app.schemas.customer_schema import CustomerRequest, CustomerResponse
from app.services import customer_service


class CustomerController:
    def create_customer(self, database_connection, customer_request):
        try:
            return customer_service.create_customer(database_connection, customer_request)
        except HTTPException:
            raise
        except errors.DataError:
            raise HTTPException(status_code=400, detail="Invalid data value")
        except Exception as error:
            print(error)
            raise HTTPException(status_code=500, detail="Something went wrong")

    def get_all_customers(self, database_connection):
        try:
            return customer_service.get_all_customers(database_connection)
        except HTTPException:
            raise
        except errors.DataError:
            raise HTTPException(status_code=400, detail="Invalid data value")
        except Exception as error:
            print(error)
            raise HTTPException(status_code=500, detail="Something went wrong")

    def get_customer_by_id(self, database_connection, customer_id):
        try:
            return customer_service.get_customer_by_id(database_connection, customer_id)
        except HTTPException:
            raise
        except errors.DataError:
            raise HTTPException(status_code=400, detail="Invalid data value")
        except Exception as error:
            print(error)
            raise HTTPException(status_code=500, detail="Something went wrong")

    def update_customer(self, database_connection, customer_id, customer_request):
        try:
            return customer_service.update_customer(database_connection, customer_id, customer_request)
        except HTTPException:
            raise
        except errors.DataError:
            raise HTTPException(status_code=400, detail="Invalid data value")
        except Exception as error:
            print(error)
            raise HTTPException(status_code=500, detail="Something went wrong")

    def delete_customer(self, database_connection, customer_id):
        try:
            customer_service.delete_customer(database_connection, customer_id)
        except HTTPException:
            raise
        except errors.DataError:
            raise HTTPException(status_code=400, detail="Invalid data value")
        except Exception as error:
            print(error)
            raise HTTPException(status_code=500, detail="Something went wrong")


customer_controller = CustomerController()

customer_router = APIRouter(prefix="/customers", tags=["Customers"])


@customer_router.post("/", response_model=CustomerResponse, status_code=201)
def create_customer(customer_request: CustomerRequest, database_connection=Depends(get_database_connection)):
    return customer_controller.create_customer(database_connection, customer_request)


@customer_router.get("/", response_model=list[CustomerResponse])
def get_all_customers(database_connection=Depends(get_database_connection)):
    return customer_controller.get_all_customers(database_connection)


@customer_router.get("/{customer_id}", response_model=CustomerResponse)
def get_customer_by_id(customer_id: int, database_connection=Depends(get_database_connection)):
    return customer_controller.get_customer_by_id(database_connection, customer_id)


@customer_router.put("/{customer_id}", response_model=CustomerResponse)
def update_customer(customer_id: int, customer_request: CustomerRequest, database_connection=Depends(get_database_connection)):
    return customer_controller.update_customer(database_connection, customer_id, customer_request)


@customer_router.delete("/{customer_id}", status_code=204)
def delete_customer(customer_id: int, database_connection=Depends(get_database_connection)):
    customer_controller.delete_customer(database_connection, customer_id)


















# from fastapi import APIRouter, Depends
#
# from app.database.connection import get_database_connection
# from app.schemas.customer_schema import CustomerRequest, CustomerResponse
# from app.services import customer_service
#
# customer_router = APIRouter(prefix="/customers", tags=["Customers"])
#
#
# @customer_router.post("/", response_model=CustomerResponse, status_code=201)
# def create_customer(
#     customer_request: CustomerRequest,
#     database_connection=Depends(get_database_connection),
# ):
#     return customer_service.create_customer(database_connection, customer_request)
#
#
# @customer_router.get("/", response_model=list[CustomerResponse])
# def get_all_customers(database_connection=Depends(get_database_connection)):
#     return customer_service.get_all_customers(database_connection)
#
#
# @customer_router.get("/{customer_id}", response_model=CustomerResponse)
# def get_customer_by_id(
#     customer_id: int,
#     database_connection=Depends(get_database_connection),
# ):
#     return customer_service.get_customer_by_id(database_connection, customer_id)
#
#
# @customer_router.put("/{customer_id}", response_model=CustomerResponse)
# def update_customer(
#     customer_id: int,
#     customer_request: CustomerRequest,
#     database_connection=Depends(get_database_connection),
# ):
#     return customer_service.update_customer(database_connection, customer_id, customer_request)
#
#
# @customer_router.delete("/{customer_id}", status_code=204)
# def delete_customer(
#     customer_id: int,
#     database_connection=Depends(get_database_connection),
# ):
#     customer_service.delete_customer(database_connection, customer_id)