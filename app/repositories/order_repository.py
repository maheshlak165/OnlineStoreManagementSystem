from psycopg.rows import class_row

from app.models.order import Order, OrderItem


def get_product_for_update(database_connection, product_id):
    # FOR UPDATE: transaction එක ඉවර වෙනකම් මේ product row එක lock වෙනවා
    return database_connection.execute(
        "SELECT * FROM products WHERE product_id = %s FOR UPDATE",
        (product_id,),
    ).fetchone()


def change_product_stock(database_connection, product_id, quantity_change):
    database_connection.execute(
        "UPDATE products SET stock_quantity = stock_quantity + %s WHERE product_id = %s",
        (quantity_change, product_id),
    )


def create_order(database_connection, customer_id, total_amount):
    with database_connection.cursor(row_factory=class_row(Order)) as cursor:
        cursor.execute(
            "INSERT INTO orders (customer_id, total_amount) VALUES (%s, %s) RETURNING *",
            (customer_id, total_amount),
        )
        return cursor.fetchone()


def create_order_item(database_connection, order_id, product_id, quantity, unit_price, subtotal):
    database_connection.execute(
        """
        INSERT INTO order_items (order_id, product_id, quantity, unit_price, subtotal)
        VALUES (%s, %s, %s, %s, %s)
        """,
        (order_id, product_id, quantity, unit_price, subtotal),
    )


def get_order_items(database_connection, order_id):
    with database_connection.cursor(row_factory=class_row(OrderItem)) as cursor:
        cursor.execute(
            "SELECT * FROM order_items WHERE order_id = %s ORDER BY product_id",
            (order_id,),
        )
        return cursor.fetchall()


def get_all_orders(database_connection):
    with database_connection.cursor(row_factory=class_row(Order)) as cursor:
        cursor.execute("SELECT * FROM orders ORDER BY order_id")
        return cursor.fetchall()


def get_orders_by_customer(database_connection, customer_id):
    with database_connection.cursor(row_factory=class_row(Order)) as cursor:
        cursor.execute(
            "SELECT * FROM orders WHERE customer_id = %s ORDER BY order_id",
            (customer_id,),
        )
        return cursor.fetchall()


def get_order_by_id(database_connection, order_id):
    with database_connection.cursor(row_factory=class_row(Order)) as cursor:
        cursor.execute("SELECT * FROM orders WHERE order_id = %s", (order_id,))
        return cursor.fetchone()


def get_order_for_update(database_connection, order_id):
    with database_connection.cursor(row_factory=class_row(Order)) as cursor:
        cursor.execute("SELECT * FROM orders WHERE order_id = %s FOR UPDATE", (order_id,))
        return cursor.fetchone()


def update_order_status(database_connection, order_id, status):
    database_connection.execute(
        "UPDATE orders SET status = %s WHERE order_id = %s",
        (status, order_id),
    )