from fastapi import APIRouter, Depends, HTTPException
from psycopg import errors

from app.database.connection import get_database_connection
from app.schemas.category_schema import CategoryRequest, CategoryResponse
from app.services import category_service


class CategoryController:
    def create_category(self, database_connection, category_request):
        try:
            return category_service.create_category(database_connection, category_request)
        except HTTPException:
            raise
        except errors.DataError:
            raise HTTPException(status_code=400, detail="Invalid data value")
        except Exception as error:
            print(error)
            raise HTTPException(status_code=500, detail="Something went wrong")

    def get_all_categories(self, database_connection):
        try:
            return category_service.get_all_categories(database_connection)
        except HTTPException:
            raise
        except errors.DataError:
            raise HTTPException(status_code=400, detail="Invalid data value")
        except Exception as error:
            print(error)
            raise HTTPException(status_code=500, detail="Something went wrong")

    def get_category_by_id(self, database_connection, category_id):
        try:
            return category_service.get_category_by_id(database_connection, category_id)
        except HTTPException:
            raise
        except errors.DataError:
            raise HTTPException(status_code=400, detail="Invalid data value")
        except Exception as error:
            print(error)
            raise HTTPException(status_code=500, detail="Something went wrong")

    def update_category(self, database_connection, category_id, category_request):
        try:
            return category_service.update_category(database_connection, category_id, category_request)
        except HTTPException:
            raise
        except errors.DataError:
            raise HTTPException(status_code=400, detail="Invalid data value")
        except Exception as error:
            print(error)
            raise HTTPException(status_code=500, detail="Something went wrong")

    def delete_category(self, database_connection, category_id):
        try:
            category_service.delete_category(database_connection, category_id)
        except HTTPException:
            raise
        except errors.DataError:
            raise HTTPException(status_code=400, detail="Invalid data value")
        except Exception as error:
            print(error)
            raise HTTPException(status_code=500, detail="Something went wrong")


category_controller = CategoryController()

category_router = APIRouter(prefix="/categories", tags=["Categories"])


@category_router.post("/", response_model=CategoryResponse, status_code=201)
def create_category(category_request: CategoryRequest, database_connection=Depends(get_database_connection)):
    return category_controller.create_category(database_connection, category_request)


@category_router.get("/", response_model=list[CategoryResponse])
def get_all_categories(database_connection=Depends(get_database_connection)):
    return category_controller.get_all_categories(database_connection)


@category_router.get("/{category_id}", response_model=CategoryResponse)
def get_category_by_id(category_id: int, database_connection=Depends(get_database_connection)):
    return category_controller.get_category_by_id(database_connection, category_id)


@category_router.put("/{category_id}", response_model=CategoryResponse)
def update_category(category_id: int, category_request: CategoryRequest, database_connection=Depends(get_database_connection)):
    return category_controller.update_category(database_connection, category_id, category_request)


@category_router.delete("/{category_id}", status_code=204)
def delete_category(category_id: int, database_connection=Depends(get_database_connection)):
    category_controller.delete_category(database_connection, category_id)




















# from fastapi import APIRouter, Depends
#
# from app.database.connection import get_database_connection
# from app.schemas.category_schema import CategoryRequest, CategoryResponse
# from app.services import category_service
#
# category_router = APIRouter(prefix="/categories", tags=["Categories"])
#
#
# @category_router.post("/", response_model=CategoryResponse, status_code=201)
# def create_category(category_request: CategoryRequest,
#                     database_connection=Depends(get_database_connection)):
#     return category_service.create_category(database_connection, category_request)
#
#
# @category_router.get("/", response_model=list[CategoryResponse])
# def get_all_categories(database_connection=Depends(get_database_connection)):
#     return category_service.get_all_categories(database_connection)
#
#
# @category_router.get("/{category_id}", response_model=CategoryResponse)
# def get_category_by_id(category_id: int,
#                        database_connection=Depends(get_database_connection)):
#     return category_service.get_category_by_id(database_connection, category_id)
#
#
# @category_router.put("/{category_id}", response_model=CategoryResponse)
# def update_category(category_id: int, category_request: CategoryRequest,
#                     database_connection=Depends(get_database_connection)):
#     return category_service.update_category(database_connection, category_id, category_request)
#
#
# @category_router.delete("/{category_id}", status_code=204)
# def delete_category(category_id: int,
#                     database_connection=Depends(get_database_connection)):
#     category_service.delete_category(database_connection, category_id)