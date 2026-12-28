
import sys
from pathlib import Path

import pandas as pd

# Add src directory to Python path
PROJECT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_DIR / "src"))

from database import execute_query


TEST_CASES = [
    {
        "question": "What is the total sales?",
        "sql": "SELECT SUM(sales) AS result FROM sales",
        "expected": 824300
    },
    {
        "question": "How many orders are there?",
        "sql": "SELECT COUNT(*) AS result FROM sales",
        "expected": 20
    },
    {
        "question": "What is the highest single order value?",
        "sql": "SELECT MAX(sales) AS result FROM sales",
        "expected": 135000
    },
    {
        "question": "What is the lowest single order value?",
        "sql": "SELECT MIN(sales) AS result FROM sales",
        "expected": 4800
    },
    {
        "question": "What is the average order value?",
        "sql": "SELECT AVG(sales) AS result FROM sales",
        "expected": 41215
    },
    {
        "question": "How many different products are there?",
        "sql": "SELECT COUNT(DISTINCT product) AS result FROM sales",
        "expected": 7
    },
    {
        "question": "How many different regions are there?",
        "sql": "SELECT COUNT(DISTINCT region) AS result FROM sales",
        "expected": 4
    },
    {
        "question": "What is the total quantity sold?",
        "sql": "SELECT SUM(quantity) AS result FROM sales",
        "expected": 74
    },
    {
        "question": "What are the total sales in Chennai?",
        "sql": "SELECT SUM(sales) AS result FROM sales WHERE region = 'Chennai'",
        "expected": 341000
    },
    {
        "question": "What are the total sales in Madurai?",
        "sql": "SELECT SUM(sales) AS result FROM sales WHERE region = 'Madurai'",
        "expected": 200000
    },
    {
        "question": "What are the total sales in Trichy?",
        "sql": "SELECT SUM(sales) AS result FROM sales WHERE region = 'Trichy'",
        "expected": 153500
    },
    {
        "question": "What are the total sales in Coimbatore?",
        "sql": "SELECT SUM(sales) AS result FROM sales WHERE region = 'Coimbatore'",
        "expected": 129800
    },
    {
        "question": "Which product has the highest total sales?",
        "sql": """
            SELECT product FROM sales
            GROUP BY product
            ORDER BY SUM(sales) DESC LIMIT 1
        """,
        "expected": "Laptop"
    },
    {
        "question": "Which product has the lowest total sales?",
        "sql": """
            SELECT product FROM sales
            GROUP BY product
            ORDER BY SUM(sales) ASC LIMIT 1
        """,
        "expected": "Mouse"
    },
    {
        "question": "What is the total sales of Electronics?",
        "sql": """
            SELECT SUM(sales) AS result
            FROM sales WHERE category = 'Electronics'
        """,
        "expected": 766000
    },
    {
        "question": "What is the total sales of Accessories?",
        "sql": """
            SELECT SUM(sales) AS result
            FROM sales WHERE category = 'Accessories'
        """,
        "expected": 58300
    },
    {
        "question": "Which region has the highest sales?",
        "sql": """
            SELECT region FROM sales
            GROUP BY region
            ORDER BY SUM(sales) DESC LIMIT 1
        """,
        "expected": "Chennai"
    },
    {
        "question": "How many Laptop orders are there?",
        "sql": """
            SELECT COUNT(*) AS result
            FROM sales WHERE product = 'Laptop'
        """,
        "expected": 4
    },
    {
        "question": "What is the total Laptop sales?",
        "sql": """
            SELECT SUM(sales) AS result
            FROM sales WHERE product = 'Laptop'
        """,
        "expected": 360000
    },
    {
        "question": "What is the total sales in January?",
        "sql": """
            SELECT SUM(sales) AS result
            FROM sales
            WHERE strftime('%m', order_date) = '01'
        """,
        "expected": 180000
    }
]


def run_tests():

    passed = 0
    failed = 0

    print("\nAI DATA ANALYST ASSISTANT")
    print("20 QUESTION TESTING REPORT")
    print("=" * 50)

    for index, test in enumerate(TEST_CASES, start=1):

        try:

            result = execute_query(test["sql"])

            actual = result.iloc[0, 0]

            if isinstance(test["expected"], (int, float)):
                success = (
                    pd.notna(actual)
                    and abs(float(actual) - float(test["expected"])) < 0.01
                )
            else:
                success = actual == test["expected"]

            if success:
                passed += 1
                status = "PASS"
            else:
                failed += 1
                status = "FAIL"

            print(f"\n{index}. {test['question']}")
            print(f"Expected: {test['expected']}")
            print(f"Actual:   {actual}")
            print(f"Status:   {status}")

        except Exception as error:

            failed += 1
            print(f"\n{index}. {test['question']}")
            print(f"ERROR: {error}")

    print("\n" + "=" * 50)
    print(f"Total Questions: {len(TEST_CASES)}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")

    accuracy = (passed / len(TEST_CASES)) * 100

    print(f"Test Accuracy: {accuracy:.2f}%")
    print("=" * 50)


if __name__ == "__main__":
    run_tests()
