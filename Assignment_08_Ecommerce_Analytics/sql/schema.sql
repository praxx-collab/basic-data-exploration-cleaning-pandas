-- Drop tables if they already exist

DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS customers;

---------------------------------------------------

CREATE TABLE customers (

    customer_id INTEGER PRIMARY KEY,
    customer_name TEXT NOT NULL,
    email TEXT,
    registration_date DATE,
    customer_type TEXT

);

---------------------------------------------------

CREATE TABLE products (

    product_id INTEGER PRIMARY KEY,
    product_name TEXT NOT NULL,
    category TEXT,
    subcategory TEXT,
    cost_price REAL

);

---------------------------------------------------

CREATE TABLE orders (

    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    order_date DATE,
    payment_method TEXT,
    order_status TEXT,
    region_code TEXT,

    FOREIGN KEY(customer_id)
        REFERENCES customers(customer_id)

);

---------------------------------------------------

CREATE TABLE order_items (

    order_item_id INTEGER PRIMARY KEY,
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    unit_price REAL,
    discount_price REAL,
    total_price REAL,

    FOREIGN KEY(order_id)
        REFERENCES orders(order_id),

    FOREIGN KEY(product_id)
        REFERENCES products(product_id)

);