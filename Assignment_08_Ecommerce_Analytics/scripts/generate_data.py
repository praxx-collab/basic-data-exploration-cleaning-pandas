import pandas as pd
import random
from faker import Faker
import os

fake = Faker()

random.seed(42)
Faker.seed(42)

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Create output folder
(BASE_DIR / "data" / "raw").mkdir(parents=True, exist_ok=True)

NUM_CUSTOMERS = 500
NUM_PRODUCTS = 500
NUM_ORDERS = 500
NUM_ORDER_ITEMS = 1000

# -----------------------------
# Generate Customers Dataset
# -----------------------------

customer_types = [
    "Regular",
    "Premium",
    "VIP"
]

customers = []

for i in range(1, NUM_CUSTOMERS + 1):

    customers.append({
        "customer_id": i,
        "customer_name": fake.name(),
        "email": fake.email(),
        "registration_date": fake.date_between(
            start_date="-5y",
            end_date="today"
        ),
        "customer_type": random.choice(customer_types)
    })

customers_df = pd.DataFrame(customers)

customers_df.to_csv(
    BASE_DIR / "data" / "raw" / "customers.csv",
    index=False
)

print("customers.csv created successfully!")

# -----------------------------
# Generate Products Dataset
# -----------------------------

catalog = {
    "Electronics": [
        ("Laptop", "Computers"),
        ("Smartphone", "Mobiles"),
        ("Tablet", "Mobiles"),
        ("Smartwatch", "Wearables"),
        ("Headphones", "Audio")
    ],
    "Fashion": [
        ("T-Shirt", "Clothing"),
        ("Jeans", "Clothing"),
        ("Jacket", "Outerwear"),
        ("Sneakers", "Footwear"),
        ("Hoodie", "Clothing")
    ],
    "Home": [
        ("Mixer", "Kitchen"),
        ("Microwave", "Kitchen"),
        ("Coffee Maker", "Kitchen"),
        ("Cookware Set", "Cookware"),
        ("Vacuum Cleaner", "Appliances")
    ],
    "Sports": [
        ("Football", "Outdoor"),
        ("Cricket Bat", "Outdoor"),
        ("Yoga Mat", "Fitness"),
        ("Dumbbells", "Fitness"),
        ("Tennis Racket", "Outdoor")
    ],
    "Books": [
        ("Programming Book", "Education"),
        ("Science Book", "Education"),
        ("Biography", "Literature"),
        ("Novel", "Literature"),
        ("Comics", "Entertainment")
    ]
}

products = []

for i in range(1, NUM_PRODUCTS + 1):

    category = random.choice(list(catalog.keys()))
    product_name, subcategory = random.choice(catalog[category])

    products.append({
        "product_id": i,
        "product_name": product_name,
        "category": category,
        "subcategory": subcategory,
        "cost_price": round(random.uniform(100, 5000), 2)
    })

products_df = pd.DataFrame(products)

products_df.to_csv(
    BASE_DIR / "data" / "raw" / "products.csv",
    index=False
)

print("products.csv created successfully!")

# -----------------------------
# Generate Orders Dataset
# -----------------------------

payment_methods = [
    "Credit Card",
    "Debit Card",
    "UPI",
    "Net Banking",
    "Cash on Delivery"
]

statuses = [
    "Delivered",
    "Cancelled",
    "Returned",
    "Shipped"
]

regions = [
    "North",
    "South",
    "East",
    "West",
    "Central"
]

orders = []

for i in range(1, NUM_ORDERS + 1):

    orders.append({
        "order_id": i,
        "customer_id": random.randint(1, NUM_CUSTOMERS),
        "order_date": fake.date_between(
            start_date="-2y",
            end_date="today"
        ),
        "payment_method": random.choice(payment_methods),
        "order_status": random.choice(statuses),
        "region_code": random.choice(regions)
    })

orders_df = pd.DataFrame(orders)

orders_df.to_csv(
    BASE_DIR / "data" / "raw" / "orders.csv",
    index=False
)

print("orders.csv created successfully!")

# -----------------------------
# Generate Order Items Dataset
# -----------------------------

order_items = []

for i in range(1, NUM_ORDER_ITEMS + 1):

    quantity = random.randint(1, 5)

    unit_price = round(random.uniform(100, 5000), 2)

    discount_price = round(
        unit_price * random.uniform(0.05, 0.30),
        2
    )

    total_price = round(
        quantity * (unit_price - discount_price),
        2
    )

    order_items.append({
        "order_item_id": i,
        "order_id": random.randint(1, NUM_ORDERS),
        "product_id": random.randint(1, NUM_PRODUCTS),
        "quantity": quantity,
        "unit_price": unit_price,
        "discount_price": discount_price,
        "total_price": total_price
    })

order_items_df = pd.DataFrame(order_items)

order_items_df.to_csv(
    BASE_DIR / "data" / "raw" / "order_items.csv",
    index=False
)

print("order_items.csv created successfully!")