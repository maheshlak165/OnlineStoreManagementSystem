from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal


@dataclass
class OrderItem:
    order_item_id: int
    order_id: int
    product_id: int
    quantity: int
    unit_price: Decimal
    subtotal: Decimal


@dataclass
class Order:
    order_id: int
    customer_id: int
    order_date: datetime
    total_amount: Decimal
    status: str
    items: list[OrderItem] = field(default_factory=list)