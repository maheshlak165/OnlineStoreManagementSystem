from fastapi import APIRouter, Depends, HTTPException
from psycopg import errors

from app.database.connection import get_database_connection
from app.schemas.product_schema import ProductRequest, ProductResponse
from app.services import product_service


class ProductController:
    def create_product(self, database_connection, product_request):
        try:
            return product_service.create_product(database_connection, product_request)
        except HTTPException:
            raise
        except errors.DataError:
            raise HTTPException(status_code=400, detail="Invalid data value")
        except Exception as error:
            print(error)
            raise HTTPException(status_code=500, detail="Something went wrong")

    def get_all_products(self, database_connection):
        try:
            return product_service.get_all_products(database_connection)
        except HTTPException:
            raise
        except errors.DataError:
            raise HTTPException(status_code=400, detail="Invalid data value")
        except Exception as error:
            print(error)
            raise HTTPException(status_code=500, detail="Something went wrong")

    def get_product_by_id(self, database_connection, product_id):
        try:
            return product_service.get_product_by_id(database_connection, product_id)
        except HTTPException:
            raise
        except errors.DataError:
            raise HTTPException(status_code=400, detail="Invalid data value")
        except Exception as error:
            print(error)
            raise HTTPException(status_code=500, detail="Something went wrong")

    def get_products_by_category(self, database_connection, category_id):
        try:
            return product_service.get_products_by_category(database_connection, category_id)
        except HTTPException:
            raise
        except errors.DataError:
            raise HTTPException(status_code=400, detail="Invalid data value")
        except Exception as error:
            print(error)
            raise HTTPException(status_code=500, detail="Something went wrong")

    def update_product(self, database_connection, product_id, product_request):
        try:
            return product_service.update_product(database_connection, product_id, product_request)
        except HTTPException:
            raise
        except errors.DataError:
            raise HTTPException(status_code=400, detail="Invalid data value")
        except Exception as error:
            print(error)
            raise HTTPException(status_code=500, detail="Something went wrong")

    def delete_product(self, database_connection, product_id):
        try:
            product_service.delete_product(database_connection, product_id)
        except HTTPException:
            raise
        except errors.DataError:
            raise HTTPException(status_code=400, detail="Invalid data value")
        except Exception as error:
            print(error)
            raise HTTPException(status_code=500, detail="Something went wrong")


product_controller = ProductController()

product_router = APIRouter(prefix="/products", tags=["Products"])


@product_router.post("/", response_model=ProductResponse, status_code=201)
def create_product(product_request: ProductRequest, database_connection=Depends(get_database_connection)):
    return product_controller.create_product(database_connection, product_request)


@product_router.get("/", response_model=list[ProductResponse])
def get_all_products(database_connection=Depends(get_database_connection)):
    return product_controller.get_all_products(database_connection)


@product_router.get("/category/{category_id}", response_model=list[ProductResponse])
def get_products_by_category(category_id: int, database_connection=Depends(get_database_connection)):
    return product_controller.get_products_by_category(database_connection, category_id)


@product_router.get("/{product_id}", response_model=ProductResponse)
def get_product_by_id(product_id: int, database_connection=Depends(get_database_connection)):
    return product_controller.get_product_by_id(database_connection, product_id)


@product_router.put("/{product_id}", response_model=ProductResponse)
def update_product(product_id: int, product_request: ProductRequest, database_connection=Depends(get_database_connection)):
    return product_controller.update_product(database_connection, product_id, product_request)


@product_router.delete("/{product_id}", status_code=204)
def delete_product(product_id: int, database_connection=Depends(get_database_connection)):
    product_controller.delete_product(database_connection, product_id)





















# from fastapi import APIRouter, Depends
#
# from app.database.connection import get_database_connection
# from app.schemas.product_schema import ProductRequest, ProductResponse
# from app.services import product_service
#
# product_router = APIRouter(prefix="/products", tags=["Products"])
#
#
# @product_router.post("/", response_model=ProductResponse, status_code=201)
# def create_product(product_request: ProductRequest,
#                    database_connection=Depends(get_database_connection)):
#     return product_service.create_product(database_connection, product_request)
#
#
# @product_router.get("/", response_model=list[ProductResponse])
# def get_all_products(database_connection=Depends(get_database_connection)):
#     return product_service.get_all_products(database_connection)
#
#
# @product_router.get("/category/{category_id}", response_model=list[ProductResponse])
# def get_products_by_category(category_id: int,
#                              database_connection=Depends(get_database_connection)):
#     return product_service.get_products_by_category(database_connection, category_id)
#
#
# @product_router.get("/{product_id}", response_model=ProductResponse)
# def get_product_by_id(product_id: int,
#                       database_connection=Depends(get_database_connection)):
#     return product_service.get_product_by_id(database_connection, product_id)
#
#
# @product_router.put("/{product_id}", response_model=ProductResponse)
# def update_product(product_id: int, product_request: ProductRequest,
#                    database_connection=Depends(get_database_connection)):
#     return product_service.update_product(database_connection, product_id, product_request)
#
#
# @product_router.delete("/{product_id}", status_code=204)
# def delete_product(product_id: int,
#                    database_connection=Depends(get_database_connection)):
#     product_service.delete_product(database_connection, product_id)