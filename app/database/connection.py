import os
import psycopg
from pathlib import Path


from dotenv import load_dotenv
from psycopg.rows import dict_row

load_dotenv()

def get_database_connection():

    database_connection = psycopg.connect(
        dbname=os.getenv("DATABASE_NAME"),
        host=os.getenv("DATABASE_HOST"),
        port=os.getenv("DATABASE_PORT"),
        user=os.getenv("DATABASE_USERNAME"),
        password=os.getenv("DATABASE_PASSWORD"),
        row_factory=dict_row,
        autocommit=True,
    )

    try:
        yield database_connection
    finally:
        database_connection.close()

def create_database_tables():
    schema_file_path = Path(__file__).resolve().parents[2] / "sql" / "schema.sql"
    schema_query = schema_file_path.read_text(encoding="utf-8")

    for database_connection in get_database_connection():
        database_connection.execute(schema_query)