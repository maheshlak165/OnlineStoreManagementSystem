from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI

from app.controllers.category_controller import category_router
from app.controllers.customer_controller import customer_router
from app.controllers.order_controller import order_router
from app.controllers.product_controller import product_router
from app.database.connection import create_database_tables


@asynccontextmanager
async def application_lifespan(application: FastAPI):
    create_database_tables()
    yield


application = FastAPI(
    title="Online Store Management System",
    version="1.0",
    lifespan=application_lifespan,
    contact={
        "name": "Mahesh Lakmal",
        "email": "maheshlakmal165@gmail.com",
    }
)

application.include_router(customer_router)
application.include_router(category_router)
application.include_router(product_router)
application.include_router(order_router)

if __name__ == "__main__":
    uvicorn.run(application, host="127.0.0.1", port=8000)




