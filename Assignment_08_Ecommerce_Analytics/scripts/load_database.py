import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR= Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "database" / "ecommerce.db"

SCHEMA_PATH = BASE_DIR / "sql" / "schema.sql"

CUSTOMERS_CSV = BASE_DIR / "data" / "cleaned" / "customers.csv"
PRODUCTS_CSV = BASE_DIR / "data" / "cleaned" / "products.csv"
ORDERS_CSV = BASE_DIR / "data" / "cleaned" / "orders.csv"
ORDER_ITEMS_CSV = BASE_DIR / "data" / "cleaned" / "order_items.csv"

conn = sqlite3.connect(DB_PATH)

cursor = conn.cursor()

with open(SCHEMA_PATH, "r") as file:
    schema = file.read()

cursor.executescript(schema)

customers = pd.read_csv(CUSTOMERS_CSV)

products = pd.read_csv(PRODUCTS_CSV)

orders = pd.read_csv(ORDERS_CSV)

order_items = pd.read_csv(ORDER_ITEMS_CSV)

customers.to_sql(
    "customers",
    conn,
    if_exists="append",
    index=False
)

products.to_sql(
    "products",
    conn,
    if_exists="append",
    index=False
)

orders.to_sql(
    "orders",
    conn,
    if_exists="append",
    index=False
)

order_items.to_sql(
    "order_items",
    conn,
    if_exists="append",
    index=False
)

tables = [
    "customers",
    "products",
    "orders",
    "order_items"
]

print("\n========== DATABASE SUMMARY ==========\n")

for table in tables:

    cursor.execute(f"SELECT COUNT(*) FROM {table}")

    count = cursor.fetchone()[0]

    print(f"{table}: {count} rows")

conn.commit()

conn.close()

print("\nDatabase created successfully!")

