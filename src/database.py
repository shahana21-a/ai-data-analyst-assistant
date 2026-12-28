

import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

CSV_PATH = BASE_DIR / "data" / "sales_data.csv"
DB_PATH = BASE_DIR / "data" / "sales.db"


def create_database():
    """Load CSV dataset into SQLite."""

    if not CSV_PATH.exists():
        raise FileNotFoundError(
            f"CSV file not found: {CSV_PATH}"
        )

    df = pd.read_csv(CSV_PATH)

    connection = sqlite3.connect(DB_PATH)

    try:
        df.to_sql(
            "sales",
            connection,
            if_exists="replace",
            index=False
        )

        print("Database created successfully!")
        print(f"Total records loaded: {len(df)}")

    finally:
        connection.close()


def get_connection():
    """Create a read-only SQLite connection."""

    if not DB_PATH.exists():
        raise FileNotFoundError("Database does not exist.")

    connection = sqlite3.connect(
        f"{DB_PATH.as_uri()}?mode=ro",
        uri=True,
        timeout=5
    )

    connection.execute("PRAGMA query_only = ON")

    return connection


def get_table_columns():
    """Get sales table column names."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("PRAGMA table_info(sales)")

        return [row[1] for row in cursor.fetchall()]

    finally:
        connection.close()


def execute_query(query: str):
    """Validate and execute a read-only SQL query."""

    from sql_validator import validate_sql

    is_valid, message = validate_sql(query)

    if not is_valid:
        raise ValueError(message)

    connection = get_connection()

    try:
        result = pd.read_sql_query(
            query,
            connection
        )

        return result

    finally:
        connection.close()


if __name__ == "__main__":

    print("Available columns:")
    print(get_table_columns())

query = """
       SELECT product, SUM(sales) AS total_sales
       FROM sales
       GROUP BY product
       ORDER BY total_sales DESC
       """
print("\nExecuting SQL query:")

result = execute_query(query)

print(result)
