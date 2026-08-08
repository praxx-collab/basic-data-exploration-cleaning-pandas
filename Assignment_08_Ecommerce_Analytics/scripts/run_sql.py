import sqlite3
from pathlib import Path

# Project Root
BASE_DIR = Path(__file__).resolve().parent.parent

# Database Path
DB_PATH = BASE_DIR / "database" / "ecommerce.db"

# SQL Files

SQL_FILES = [

    BASE_DIR / "sql" / "basic_queries.sql",

    BASE_DIR / "sql" / "intermediate_queries.sql",

    BASE_DIR / "sql" / "advanced_queries.sql"

]
# Connect to SQLite
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

query_number = 1

for sql_file in SQL_FILES:

    with open(sql_file, "r") as file:
        sql_script = file.read()

    queries = sql_script.split(";")

    for query in queries:

        query = query.strip()

        # Skip empty queries
        if not query:
            continue

        # Remove comment lines
        lines = query.split("\n")

        clean_query = "\n".join(

            line for line in lines

            if not line.strip().startswith("--")

        ).strip()

        if not clean_query:
            continue

        print("\n" + "=" * 60)
        print(f"QUERY {query_number}")
        print("=" * 60)

        try:

            cursor.execute(clean_query)

            if cursor.description:

                columns = [column[0] for column in cursor.description]

                print("\t".join(columns))
                print("-" * 60)

                rows = cursor.fetchall()

                if rows:

                    for row in rows:

                        print("\t".join(str(value) for value in row))

                else:

                    print("No records found.")

            conn.commit()

        except Exception as e:

            print("Error:")
            print(e)

        query_number += 1

# Close connection
cursor.close()
conn.close()

print("\nAll queries executed successfully!")