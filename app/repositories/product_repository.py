from psycopg.rows import class_row

from app.models.product import Product


def create_product(database_connection, product_request):
    with database_connection.cursor(row_factory=class_row(Product)) as cursor:
        cursor.execute(
            """
            INSERT INTO products (product_name, description, price, stock_quantity, category_id)
            VALUES (%s, %s, %s, %s, %s)
            RETURNING *
            """,
            (product_request.product_name, product_request.description, product_request.price,
             product_request.stock_quantity, product_request.category_id),
        )
        return cursor.fetchone()


def get_all_products(database_connection):
    with database_connection.cursor(row_factory=class_row(Product)) as cursor:
        cursor.execute("SELECT * FROM products ORDER BY product_id")
        return cursor.fetchall()


def get_product_by_id(database_connection, product_id):
    with database_connection.cursor(row_factory=class_row(Product)) as cursor:
        cursor.execute("SELECT * FROM products WHERE product_id = %s", (product_id,))
        return cursor.fetchone()


def get_products_by_category(database_connection, category_id):
    with database_connection.cursor(row_factory=class_row(Product)) as cursor:
        cursor.execute(
            "SELECT * FROM products WHERE category_id = %s ORDER BY product_id",
            (category_id,),
        )
        return cursor.fetchall()


def update_product(database_connection, product_id, product_request):
    with database_connection.cursor(row_factory=class_row(Product)) as cursor:
        cursor.execute(
            """
            UPDATE products
            SET product_name = %s, description = %s, price = %s,
                stock_quantity = %s, category_id = %s
            WHERE product_id = %s
            RETURNING *
            """,
            (product_request.product_name, product_request.description, product_request.price,
             product_request.stock_quantity, product_request.category_id, product_id),
        )
        return cursor.fetchone()


def delete_product(database_connection, product_id):
    with database_connection.cursor() as cursor:
        cursor.execute("DELETE FROM products WHERE product_id = %s", (product_id,))
        return cursor.rowcount > 0