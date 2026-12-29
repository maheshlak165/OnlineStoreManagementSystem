from datetime import datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class OrderItemRequest(BaseModel):
    product_id: int = Field(gt=0)
    quantity: int = Field(gt=0)


class OrderRequest(BaseModel):
    customer_id: int = Field(gt=0)
    items: list[OrderItemRequest] = Field(min_length=1)   # අඩුම තරමේ එකක්


class OrderStatusRequest(BaseModel):
    status: Literal["Pending", "Confirmed", "Processing", "Shipped", "Delivered", "Cancelled"]


class OrderItemResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    order_item_id: int
    order_id: int
    product_id: int
    quantity: int
    unit_price: Decimal
    subtotal: Decimal


class OrderResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    order_id: int
    customer_id: int
    order_date: datetime
    total_amount: Decimal
    status: str
    items: list[OrderItemResponse]