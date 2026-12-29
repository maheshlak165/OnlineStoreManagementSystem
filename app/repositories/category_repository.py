from psycopg.rows import class_row

from app.models.category import Category


def create_category(database_connection, category_request):
    with database_connection.cursor(row_factory=class_row(Category)) as cursor:
        cursor.execute(
            "INSERT INTO categories (category_name, description) VALUES (%s, %s) RETURNING *",
            (category_request.category_name, category_request.description),
        )
        return cursor.fetchone()


def get_all_categories(database_connection):
    with database_connection.cursor(row_factory=class_row(Category)) as cursor:
        cursor.execute("SELECT * FROM categories ORDER BY category_id")
        return cursor.fetchall()


def get_category_by_id(database_connection, category_id):
    with database_connection.cursor(row_factory=class_row(Category)) as cursor:
        cursor.execute("SELECT * FROM categories WHERE category_id = %s", (category_id,))
        return cursor.fetchone()


def update_category(database_connection, category_id, category_request):
    with database_connection.cursor(row_factory=class_row(Category)) as cursor:
        cursor.execute(
            """
            UPDATE categories
            SET category_name = %s, description = %s
            WHERE category_id = %s
            RETURNING *
            """,
            (category_request.category_name, category_request.description, category_id),
        )
        return cursor.fetchone()


def delete_category(database_connection, category_id):
    with database_connection.cursor() as cursor:
        cursor.execute("DELETE FROM categories WHERE category_id = %s", (category_id,))
        return cursor.rowcount > 0