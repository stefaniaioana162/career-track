import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "careertrack.db"


def get_db_connection():
    """Create and return a connection to the SQLite database."""
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    """Create the database tables using the schema.sql file."""
    schema_path = BASE_DIR / "schema.sql"

    with get_db_connection() as connection:
        with open(schema_path, "r", encoding="utf-8") as file:
            connection.executescript(file.read())
