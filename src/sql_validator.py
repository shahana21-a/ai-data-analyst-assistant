
import sqlglot
from sqlglot import exp


def validate_sql(query: str) -> tuple[bool, str]:
    """
    Validate SQL queries.
    Only SELECT statements are allowed.
    """

    if not query or not query.strip():
        return False, "Query cannot be empty."

    try:
        # Parse SQL query
        statements = sqlglot.parse(query, read="sqlite")

        # Only one SQL statement allowed
        if len(statements) != 1 or statements[0] is None:
            return False, "Only one SQL statement is allowed."

        parsed_query = statements[0]

        # Only SELECT statements allowed
        if not isinstance(parsed_query, exp.Query):
            return False, "Only SELECT queries are allowed."

        # Block SELECT INTO
        if parsed_query.find(exp.Into):
            return False, "SELECT INTO is not allowed."

        return True, "SQL query is valid."

    except Exception:
        return False, "Invalid SQL query."


if __name__ == "__main__":

    test_queries = [
        "SELECT * FROM sales",
        "SELECT SUM(sales) FROM sales",
        "DELETE FROM sales",
        "DROP TABLE sales",
        "UPDATE sales SET quantity = 10",
        "SELECT * FROM sales; DELETE FROM sales"
    ]

    for query in test_queries:

        is_valid, message = validate_sql(query)

        print(f"\nQuery: {query}")
        print(f"Result: {message}")
