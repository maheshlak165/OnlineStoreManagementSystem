from psycopg.rows import class_row

from app.models.customer import Customer


def create_customer(database_connection, customer_request):
    with database_connection.cursor(row_factory=class_row(Customer)) as cursor:
        cursor.execute(
            """
            INSERT INTO customers (full_name, email, contact_number, delivery_address)
            VALUES (%s, %s, %s, %s)
            RETURNING *
            """,
            (
                customer_request.full_name,
                customer_request.email,
                customer_request.contact_number,
                customer_request.delivery_address,
            ),
        )
        return cursor.fetchone()


def get_all_customers(database_connection):
    with database_connection.cursor(row_factory=class_row(Customer)) as cursor:
        cursor.execute("SELECT * FROM customers ORDER BY customer_id")
        return cursor.fetchall()


def get_customer_by_id(database_connection, customer_id):
    with database_connection.cursor(row_factory=class_row(Customer)) as cursor:
        cursor.execute(
            "SELECT * FROM customers WHERE customer_id = %s",
            (customer_id,),
        )
        return cursor.fetchone()


def update_customer(database_connection, customer_id, customer_request):
    with database_connection.cursor(row_factory=class_row(Customer)) as cursor:
        cursor.execute(
            """
            UPDATE customers
            SET full_name = %s, email = %s, contact_number = %s, delivery_address = %s
            WHERE customer_id = %s
            RETURNING *
            """,
            (
                customer_request.full_name,
                customer_request.email,
                customer_request.contact_number,
                customer_request.delivery_address,
                customer_id,
            ),
        )
        return cursor.fetchone()


def delete_customer(database_connection, customer_id):
    with database_connection.cursor() as cursor:
        cursor.execute(
            "DELETE FROM customers WHERE customer_id = %s",
            (customer_id,),
        )
        return cursor.rowcount > 0