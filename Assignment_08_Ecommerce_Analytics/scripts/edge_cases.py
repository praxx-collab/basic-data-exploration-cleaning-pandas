import sqlite3
from pathlib import Path
from datetime import datetime

# Project Root
BASE_DIR = Path(__file__).resolve().parent.parent

# Database Path
DB_PATH = BASE_DIR / "database" / "ecommerce.db"

# Connect Database
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()


# --------------------------------------------------
# Test 1 : Invalid Order ID
# --------------------------------------------------

def test_invalid_order():

    print("\n========== Test 1 ==========")

    cursor.execute("""

        SELECT order_item_id, order_id

        FROM order_items

        WHERE order_id NOT IN (

            SELECT order_id
            FROM orders

        );

    """)

    rows = cursor.fetchall()

    if rows:
        print("FAILED")
        print("Invalid order_ids found:")
        print(rows)
    else:
        print("PASSED")
        print("All order_ids are valid.")


# --------------------------------------------------
# Test 2 : Discount > 100
# --------------------------------------------------

def test_discount_over_100():

    print("\n========== Test 2 ==========")

    cursor.execute("""

        SELECT order_item_id, discount_price

        FROM order_items

        WHERE discount_price > total_price;

    """)

    rows = cursor.fetchall()

    if rows:
        print("FAILED")
        print("Invalid discounts found.")
    else:
        print("PASSED")
        print("No invalid discounts found.")


# --------------------------------------------------
# Test 3 : Quantity = 0
# --------------------------------------------------

def test_zero_quantity():

    print("\n========== Test 3 ==========")

    cursor.execute("""

        SELECT order_item_id

        FROM order_items

        WHERE quantity = 0;

    """)

    rows = cursor.fetchall()

    if rows:
        print("FAILED")
        print("Zero quantity found.")
    else:
        print("PASSED")
        print("No zero quantity found.")


# --------------------------------------------------
# Test 4 : Future Order Date
# --------------------------------------------------

def test_future_date():

    print("\n========== Test 4 ==========")

    today = datetime.today().strftime("%Y-%m-%d")

    cursor.execute("""

        SELECT order_id, order_date

        FROM orders

        WHERE order_date > ?;

    """, (today,))

    rows = cursor.fetchall()

    if rows:
        print("FAILED")
        print("Future order dates found.")
    else:
        print("PASSED")
        print("No future order dates found.")


# --------------------------------------------------
# Run All Tests
# --------------------------------------------------

print("=" * 50)
print("EDGE CASE TESTING")
print("=" * 50)

test_invalid_order()
test_discount_over_100()
test_zero_quantity()
test_future_date()

cursor.close()
conn.close()