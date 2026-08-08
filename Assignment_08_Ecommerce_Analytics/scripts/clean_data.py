import pandas as pd
import re

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

(BASE_DIR / "data" / "cleaned").mkdir(parents=True, exist_ok=True)
(BASE_DIR / "output").mkdir(parents=True, exist_ok=True)


customers = pd.read_csv(BASE_DIR / "data" / "dirty" / "customers.csv")
products = pd.read_csv(BASE_DIR / "data" / "dirty" / "products.csv")
orders = pd.read_csv(BASE_DIR / "data" / "dirty"/ "orders.csv")
order_items = pd.read_csv(BASE_DIR / "data" / "dirty" / "order_items.csv")

def clean_orders(df):

    print("Cleaning Orders...")

    # Convert all dates to YYYY-MM-DD
    df["order_date"] = pd.to_datetime(
        df["order_date"],
        errors="coerce",
        dayfirst=True
    )

    df["order_date"] = df["order_date"].dt.strftime("%Y-%m-%d")

    # Replace NULL customer IDs with -1
    df["customer_id"] = df["customer_id"].fillna(-1)

    return df

def clean_products(df):

    print("Cleaning Products...")

    df["product_name"] = (
        df["product_name"]
        .str.strip()
        .str.title()
    )

    return df

def clean_order_items(df):

    print("Cleaning Order Items...")

    # Convert negative quantities to positive
    df["quantity"] = df["quantity"].abs()

    return df

def validate_emails(df):

    print("Validating Emails...")

    pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'

    invalid = df[
        ~df["email"].str.match(pattern, na=False)
    ]

    return invalid["customer_id"].tolist()

def check_referential_integrity(orders_df, order_items_df):

    print("Checking Referential Integrity...")

    invalid = order_items_df[
        ~order_items_df["order_id"].isin(
            orders_df["order_id"]
        )
    ]

    return invalid

# Count issues before cleaning
missing_customer_ids = orders["customer_id"].isnull().sum()
negative_quantities = (order_items["quantity"] < 0).sum()

# Clean the data
cleaned_orders = clean_orders(orders)
cleaned_products = clean_products(products)
cleaned_order_items = clean_order_items(order_items)

# Validate emails
invalid_emails = validate_emails(customers)

# Check referential integrity
invalid_orders = check_referential_integrity(
    cleaned_orders,
    cleaned_order_items
)

customers.to_csv(
    BASE_DIR / "data" / "cleaned" / "customers.csv",
    index=False
)

products.to_csv(
    BASE_DIR / "data" / "cleaned" / "products.csv",
    index=False
)

orders.to_csv(
    BASE_DIR / "data" / "cleaned" / "orders.csv",
    index=False
)

order_items.to_csv(
    BASE_DIR / "data" / "cleaned" /"order_items.csv",
    index=False
)

report = f"""
========== DATA CLEANING REPORT ==========

Invalid Emails Found          : {len(invalid_emails)}
Missing Customer IDs Handled  : {missing_customer_ids}
Negative Quantities Corrected : {negative_quantities}
Broken Order References       : {len(invalid_orders)}

Cleaned CSV files saved successfully!
"""

print(report)

with open(
    BASE_DIR / "output" / "cleaning_report.txt",
    "w"
) as file:
    file.write(report)