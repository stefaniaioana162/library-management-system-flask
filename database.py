
import sqlite3
from sqlite3 import Connection

from config import DATABASE_PATH, SCHEMA_PATH


def get_connection() -> Connection:
    """
    Create and return a connection to the SQLite database.

    The row_factory is set to sqlite3.Row so database rows can be accessed
    by column name, for example: row["title"].

    Returns:
        Connection: A SQLite database connection.
    """
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def create_tables() -> None:
    """
    Create the database tables using the SQL script from schema.sql.

    If the tables already exist, they are not recreated because the SQL file
    uses CREATE TABLE IF NOT EXISTS.

    Returns:
        None
    """
    try:
        with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
            schema = file.read()

        connection = get_connection()
        cursor = connection.cursor()
        cursor.executescript(schema)
        connection.commit()
        connection.close()

        print("Database tables created or checked successfully.")

    except FileNotFoundError:
        print("Error: schema.sql file was not found.")
    except sqlite3.Error as error:
        print(f"SQLite error: {error}")
    except Exception as error:
        print(f"Unexpected error: {error}")