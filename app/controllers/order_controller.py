from fastapi import APIRouter, Depends, HTTPException
from psycopg import errors

from app.database.connection import get_database_connection
from app.schemas.order_schema import OrderRequest, OrderResponse, OrderStatusRequest
from app.services import order_service


class OrderController:
    def create_order(self, database_connection, order_request):
        try:
            return order_service.create_order(database_connection, order_request)
        except HTTPException:
            raise
        except errors.DataError:
            raise HTTPException(status_code=400, detail="Invalid data value")
        except Exception as error:
            print(error)
            raise HTTPException(status_code=500, detail="Something went wrong")

    def get_all_orders(self, database_connection):
        try:
            return order_service.get_all_orders(database_connection)
        except HTTPException:
            raise
        except errors.DataError:
            raise HTTPException(status_code=400, detail="Invalid data value")
        except Exception as error:
            print(error)
            raise HTTPException(status_code=500, detail="Something went wrong")

    def get_orders_by_customer(self, database_connection, customer_id):
        try:
            return order_service.get_orders_by_customer(database_connection, customer_id)
        except HTTPException:
            raise
        except errors.DataError:
            raise HTTPException(status_code=400, detail="Invalid data value")
        except Exception as error:
            print(error)
            raise HTTPException(status_code=500, detail="Something went wrong")

    def get_order_by_id(self, database_connection, order_id):
        try:
            return order_service.get_order_by_id(database_connection, order_id)
        except HTTPException:
            raise
        except errors.DataError:
            raise HTTPException(status_code=400, detail="Invalid data value")
        except Exception as error:
            print(error)
            raise HTTPException(status_code=500, detail="Something went wrong")

    def update_order_status(self, database_connection, order_id, new_status):
        try:
            return order_service.update_order_status(database_connection, order_id, new_status)
        except HTTPException:
            raise
        except errors.DataError:
            raise HTTPException(status_code=400, detail="Invalid data value")
        except Exception as error:
            print(error)
            raise HTTPException(status_code=500, detail="Something went wrong")

    def cancel_order(self, database_connection, order_id):
        try:
            return order_service.cancel_order(database_connection, order_id)
        except HTTPException:
            raise
        except errors.DataError:
            raise HTTPException(status_code=400, detail="Invalid data value")
        except Exception as error:
            print(error)
            raise HTTPException(status_code=500, detail="Something went wrong")


order_controller = OrderController()

order_router = APIRouter(prefix="/orders", tags=["Orders"])


@order_router.post("/", response_model=OrderResponse, status_code=201)
def create_order(order_request: OrderRequest,
                 database_connection=Depends(get_database_connection)):
    return order_controller.create_order(database_connection, order_request)


@order_router.get("/", response_model=list[OrderResponse])
def get_all_orders(database_connection=Depends(get_database_connection)):
    return order_controller.get_all_orders(database_connection)


@order_router.get("/customer/{customer_id}", response_model=list[OrderResponse])
def get_orders_by_customer(customer_id: int,
                           database_connection=Depends(get_database_connection)):
    return order_controller.get_orders_by_customer(database_connection, customer_id)


@order_router.get("/{order_id}", response_model=OrderResponse)
def get_order_by_id(order_id: int,
                    database_connection=Depends(get_database_connection)):
    return order_controller.get_order_by_id(database_connection, order_id)


@order_router.patch("/{order_id}/status", response_model=OrderResponse)
def update_order_status(order_id: int, status_request: OrderStatusRequest,
                        database_connection=Depends(get_database_connection)):
    return order_controller.update_order_status(database_connection, order_id, status_request.status)


@order_router.patch("/{order_id}/cancel", response_model=OrderResponse)
def cancel_order(order_id: int,
                 database_connection=Depends(get_database_connection)):
    return order_controller.cancel_order(database_connection, order_id)




























# from fastapi import APIRouter, Depends
#
# from app.database.connection import get_database_connection
# from app.schemas.order_schema import OrderRequest, OrderResponse, OrderStatusRequest
# from app.services import order_service
#
# order_router = APIRouter(prefix="/orders", tags=["Orders"])
#
#
# @order_router.post("/", response_model=OrderResponse, status_code=201)
# def create_order(order_request: OrderRequest,
#                  database_connection=Depends(get_database_connection)):
#     return order_service.create_order(database_connection, order_request)
#
#
# @order_router.get("/", response_model=list[OrderResponse])
# def get_all_orders(database_connection=Depends(get_database_connection)):
#     return order_service.get_all_orders(database_connection)
#
#
# @order_router.get("/customer/{customer_id}", response_model=list[OrderResponse])
# def get_orders_by_customer(customer_id: int,
#                            database_connection=Depends(get_database_connection)):
#     return order_service.get_orders_by_customer(database_connection, customer_id)
#
#
# @order_router.get("/{order_id}", response_model=OrderResponse)
# def get_order_by_id(order_id: int,
#                     database_connection=Depends(get_database_connection)):
#     return order_service.get_order_by_id(database_connection, order_id)
#
#
# @order_router.patch("/{order_id}/status", response_model=OrderResponse)
# def update_order_status(order_id: int, status_request: OrderStatusRequest,
#                         database_connection=Depends(get_database_connection)):
#     return order_service.update_order_status(database_connection, order_id, status_request.status)
#
#
# @order_router.patch("/{order_id}/cancel", response_model=OrderResponse)
# def cancel_order(order_id: int,
#                  database_connection=Depends(get_database_connection)):
#     return order_service.cancel_order(database_connection, order_id)