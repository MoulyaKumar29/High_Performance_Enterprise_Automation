import sqlite3
from pathlib import Path


# Locate the project database
BASE_DIR = Path(__file__).resolve().parents[2]
DATABASE_PATH = BASE_DIR / "automation.db"


def explain_query(query, parameters=()):

    connection = sqlite3.connect(DATABASE_PATH)

    try:

        cursor = connection.cursor()

        cursor.execute(
            "EXPLAIN QUERY PLAN " + query,
            parameters
        )

        results = cursor.fetchall()

        print("\nQuery Execution Plan:")

        for result in results:
            print(result)

    finally:
        connection.close()


def main():

    print("===== INDEXED QUERY =====")

    indexed_query = """
        SELECT *
        FROM tasks
        WHERE status = ?
    """

    explain_query(indexed_query, ("pending",))

    print("\n===== NON-INDEXED QUERY =====")

    normal_query = """
        SELECT *
        FROM tasks
        WHERE name = ?
    """

    explain_query(normal_query, ("Sample Task",))


if __name__ == "__main__":

    main()