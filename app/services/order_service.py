from fastapi import HTTPException

from app.repositories import order_repository
from app.services import customer_service

STATUS_ORDER = ["Pending", "Confirmed", "Processing", "Shipped", "Delivered"]


def add_items_to_order(database_connection, order):
    order.items = order_repository.get_order_items(database_connection, order.order_id)
    return order


def create_order(database_connection, order_request):
    customer_service.get_customer_by_id(database_connection, order_request.customer_id)

    # එකම product එක දෙපාරක් එව්වොත් quantity එකතු කරනවා
    quantities = {}
    for item in order_request.items:
        quantities[item.product_id] = quantities.get(item.product_id, 0) + item.quantity

    # error එකක් ආවොත් මේ block එකේ ඔක්කොම rollback වෙනවා
    with database_connection.transaction():
        total_amount = 0
        order_lines = []

        # 1. product සහ stock check කරනවා
        for product_id, quantity in sorted(quantities.items()):
            product = order_repository.get_product_for_update(database_connection, product_id)
            if product is None:
                raise HTTPException(status_code=404, detail=f"Product {product_id} not found")
            if quantity > product["stock_quantity"]:
                raise HTTPException(
                    status_code=400,
                    detail=f"Insufficient stock for product {product_id}. "
                           f"Available: {product['stock_quantity']}",
                )
            subtotal = product["price"] * quantity
            total_amount += subtotal
            order_lines.append((product_id, quantity, product["price"], subtotal))

        # 2. order එක save කරනවා
        order = order_repository.create_order(
            database_connection, order_request.customer_id, total_amount
        )

        # 3. items save කරලා stock අඩු කරනවා
        for product_id, quantity, unit_price, subtotal in order_lines:
            order_repository.create_order_item(
                database_connection, order.order_id, product_id, quantity, unit_price, subtotal
            )
            order_repository.change_product_stock(database_connection, product_id, -quantity)

    return add_items_to_order(database_connection, order)


def get_all_orders(database_connection):
    orders = order_repository.get_all_orders(database_connection)
    return [add_items_to_order(database_connection, order) for order in orders]


def get_order_by_id(database_connection, order_id):
    order = order_repository.get_order_by_id(database_connection, order_id)
    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return add_items_to_order(database_connection, order)


def get_orders_by_customer(database_connection, customer_id):
    customer_service.get_customer_by_id(database_connection, customer_id)
    orders = order_repository.get_orders_by_customer(database_connection, customer_id)
    return [add_items_to_order(database_connection, order) for order in orders]


def update_order_status(database_connection, order_id, new_status):
    if new_status == "Cancelled":
        raise HTTPException(status_code=400, detail="Use the cancel endpoint to cancel an order")

    with database_connection.transaction():
        order = order_repository.get_order_for_update(database_connection, order_id)
        if order is None:
            raise HTTPException(status_code=404, detail="Order not found")
        # status එක ඉදිරියට විතරයි යන්න පුළුවන්
        if order.status == "Cancelled" or STATUS_ORDER.index(new_status) <= STATUS_ORDER.index(order.status):
            raise HTTPException(
                status_code=409,
                detail=f"Cannot change status from {order.status} to {new_status}",
            )
        order_repository.update_order_status(database_connection, order_id, new_status)

    return get_order_by_id(database_connection, order_id)


def cancel_order(database_connection, order_id):
    with database_connection.transaction():
        order = order_repository.get_order_for_update(database_connection, order_id)
        if order is None:
            raise HTTPException(status_code=404, detail="Order not found")
        if order.status not in ("Pending", "Confirmed"):
            raise HTTPException(
                status_code=409,
                detail=f"An order with status {order.status} cannot be cancelled",
            )

        # stock එක ආපහු එකතු කරනවා
        for item in order_repository.get_order_items(database_connection, order_id):
            order_repository.change_product_stock(database_connection, item.product_id, item.quantity)

        order_repository.update_order_status(database_connection, order_id, "Cancelled")

    return get_order_by_id(database_connection, order_id)