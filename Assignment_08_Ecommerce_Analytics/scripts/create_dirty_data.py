import pandas as pd 
import numpy as np
import os
import random
import re

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

customers = pd.read_csv(BASE_DIR / "data" / "raw" / "customers.csv")
products = pd.read_csv(BASE_DIR / "data" / "raw" / "products.csv")
orders = pd.read_csv(BASE_DIR / "data" / "raw" / "orders.csv")
order_items = pd.read_csv(BASE_DIR / "data" / "raw" / "order_items.csv")

(BASE_DIR / "data" / "cleaned").mkdir(parents=True, exist_ok=True)
(BASE_DIR / "data" / "dirty").mkdir(parents=True, exist_ok=True)

dirty_customers = customers.copy()
dirty_products = products.copy()
dirty_orders = orders.copy()
dirty_order_items = order_items.copy()

# Invalid emails(2%)
num_invalid = int(len(dirty_customers) * 0.02)

invalid_rows = random.sample(
    range(len(dirty_customers)),
    num_invalid
)

for row in invalid_rows:
    dirty_customers.loc[row, "email"] = "invalidemail.com"

# Null Customer IDs(5%)  
num_null = int(len(dirty_orders) * 0.05)

null_rows = random.sample(
    range(len(dirty_orders)),
    num_null
)

dirty_orders.loc[null_rows, "customer_id"] = np.nan

# Wrong Date Format
num_null = int(len(dirty_orders) * 0.05)

null_rows = random.sample(
    range(len(dirty_orders)),
    num_null
)

for row in null_rows:

    dt = pd.to_datetime(dirty_orders.loc[row, "order_date"])

    dirty_orders.loc[row, "order_date"] = dt.strftime("%d-%m-%Y")

# Negative Quantity of order_items(3%)
num_negative = int(len(dirty_order_items) * 0.03)

negative_rows = random.sample(
    range(len(dirty_order_items)),
    num_negative
)

for row in negative_rows:

    dirty_order_items.loc[row, "quantity"] *= -1

# Product names with extra spaces and mixed cases
num_products = int(len(dirty_products) * 0.03)

product_rows = random.sample(
    range(len(dirty_products)),
    num_products
)

for row in product_rows:

    name = dirty_products.loc[row, "product_name"]

    dirty_products.loc[row, "product_name"] = (
        "  "
        + name.upper()
        + "  "
    )

dirty_customers.to_csv(
    BASE_DIR / "data" / "dirty" / "customers.csv",
    index=False
)

dirty_products.to_csv(
    BASE_DIR / "data" / "dirty" / "products.csv",
    index=False
)

dirty_orders.to_csv(
    BASE_DIR / "data" / "dirty" / "orders.csv",
    index=False
)

dirty_order_items.to_csv(
    BASE_DIR / "data" / "dirty" / "order_items.csv",
    index=False
)

print("Dirty datasets created successfully!")

print("\n========== DATA QUALITY REPORT ==========\n")

print("Invalid Emails:")
print((dirty_customers["email"] == "invalidemail.com").sum())

print("\nNull Customer IDs:")
print(dirty_orders["customer_id"].isnull().sum())

print("\nNegative Quantities:")
print((dirty_order_items["quantity"] < 0).sum())

print("\nProduct Names with Extra Spaces:")
print(
    dirty_products["product_name"]
    .str.startswith("  ")
    .sum()
)    