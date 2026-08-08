import sqlite3
from pathlib import Path
from datetime import datetime, timedelta

# Project Root
BASE_DIR = Path(__file__).resolve().parent.parent

# Database Path
DB_PATH = BASE_DIR / "database" / "ecommerce.db"

# Connect to Database

try:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

except sqlite3.Error as e:
    print("Database Connection Error!")
    print(e)
    exit()

print("=" * 50)
print("E-COMMERCE ANALYTICS REPORT")
print("=" * 50)

# User Input
report_type = input("Enter Report Type (Daily/Weekly/Monthly): ")

start_date = input("Enter Start Date (YYYY-MM-DD): ")

end_date = input("Enter End Date (YYYY-MM-DD): ")

# Validate Date Format

try:

    datetime.strptime(start_date, "%Y-%m-%d")

    datetime.strptime(end_date, "%Y-%m-%d")

except ValueError:

    print("Invalid date format! Please use YYYY-MM-DD.")

    cursor.close()
    conn.close()

    exit()

# Total Orders

cursor.execute(

    """
    SELECT COUNT(*)
    FROM orders
    WHERE order_date BETWEEN ? AND ?;
    """,

    (start_date, end_date)

)

total_orders = cursor.fetchone()[0]

# Total Revenue

cursor.execute(

    """
    SELECT ROUND(SUM(total_price), 2)

    FROM order_items oi

    JOIN orders o
    ON oi.order_id = o.order_id

    WHERE o.order_date BETWEEN ? AND ?;
    """,

    (start_date, end_date)

)

total_revenue = cursor.fetchone()[0]

# Unique Customers

cursor.execute(

    """
    SELECT COUNT(DISTINCT customer_id)

    FROM orders

    WHERE order_date BETWEEN ? AND ?;
    """,

    (start_date, end_date)

)

unique_customers = cursor.fetchone()[0]

# Top 3 Products

cursor.execute(

    """
    SELECT

        p.product_name,

        SUM(oi.quantity) AS total_quantity

    FROM products p

    JOIN order_items oi
    ON p.product_id = oi.product_id

    JOIN orders o
    ON oi.order_id = o.order_id

    WHERE o.order_date BETWEEN ? AND ?

    GROUP BY
        p.product_name

    ORDER BY
        total_quantity DESC

    LIMIT 3;
    """,

    (start_date, end_date)

)

top_products = cursor.fetchall()
# Previous Period Calculation

start = datetime.strptime(start_date, "%Y-%m-%d")
end = datetime.strptime(end_date, "%Y-%m-%d")

days = (end - start).days + 1

previous_end = start - timedelta(days=1)
previous_start = previous_end - timedelta(days=days - 1)

# Previous Revenue

cursor.execute(

    """
    SELECT ROUND(SUM(oi.total_price),2)

    FROM order_items oi

    JOIN orders o
    ON oi.order_id = o.order_id

    WHERE o.order_date BETWEEN ? AND ?;
    """,

    (
        previous_start.strftime("%Y-%m-%d"),
        previous_end.strftime("%Y-%m-%d")
    )

)

previous_revenue = cursor.fetchone()[0]

if previous_revenue is None:
    previous_revenue = 0

if previous_revenue == 0:

    revenue_change = "N/A"

else:

    revenue_change = round(
        ((total_revenue - previous_revenue) / previous_revenue) * 100,
        2
    )

print("\n" + "=" * 50)
print("REPORT SUMMARY")
print("=" * 50)

print(f"Total Orders      : {total_orders}")

print(f"Total Revenue     : {total_revenue}")

print(f"Unique Customers  : {unique_customers}")
print("\nTop 3 Products")

for product in top_products:

    print(f"{product[0]} : {product[1]}")

print("\nComparison with Previous Period")

print(f"Previous Revenue : {previous_revenue}")

print(f"Revenue Change   : {revenue_change}%")

cursor.close()
conn.close()