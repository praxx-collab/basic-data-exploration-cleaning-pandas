# E-Commerce Analytics System

## Overview

The **E-Commerce Analytics System** is an end-to-end data engineering and analytics project developed using **Python**, **SQLite**, and **SQL**.

The objective of this project is to simulate a real-world e-commerce environment by generating synthetic datasets, introducing intentional data quality issues, cleaning the data, storing it in a relational database, performing business analytics using SQL, building a command-line reporting tool, and validating the system using edge case testing.

The project demonstrates the complete data analytics workflow from raw data generation to business reporting.

---

# Project Workflow

The project is divided into five major stages.

```
Raw Data Generation
        │
        ▼
Dirty Data Creation
        │
        ▼
Data Cleaning & Validation
        │
        ▼
SQLite Database Loading
        │
        ▼
SQL Business Analysis
        │
        ▼
Python + SQL Reporting Tool
        │
        ▼
Edge Case Testing
```

---

# Features

### 1. Synthetic Data Generation

Generated realistic e-commerce datasets using Python.

Datasets created:

- Customers
- Products
- Orders
- Order Items

The generated data contains realistic customer details, products, purchase history, pricing information, discounts, order status and regions.

---

### 2. Dirty Data Generation

To simulate real-world datasets, intentional errors were introduced into the generated data such as:

- Missing values
- Duplicate records
- Invalid emails
- Incorrect dates
- Incorrect foreign keys
- Data inconsistencies

This allows testing of the cleaning pipeline.

---

### 3. Data Cleaning

The cleaning module performs multiple validation checks including:

- Removing duplicate records
- Handling missing values
- Standardizing text
- Email validation
- Referential integrity validation
- Invalid record detection

A detailed cleaning report is generated after execution.

---

### 4. Database Creation

The cleaned datasets are loaded into a SQLite database.

Database tables include:

- customers
- products
- orders
- order_items

The database schema maintains primary key and foreign key relationships.

---

### 5. SQL Analysis

Business insights are generated using SQL queries.

The project includes:

## Basic Queries

- Total Revenue Per Category
- Top 10 Customers by Order Value
- Month-wise Order Count

## Intermediate Queries

- Customers Without Delivered Orders
- Products With More Returns Than Purchases
- Return Rate Per Category

## Advanced Queries

- Running Totals
- Product Ranking using DENSE_RANK
- Customer Gap Analysis using LAG
- Multi-Level CTE
- Customer Segmentation using NTILE
- Year-over-Year Revenue Analysis
- First/Last Category Analysis
- Cumulative Revenue Distribution
- Cohort Analysis
- Frequently Bought Together Products

Advanced SQL concepts used include:

- Window Functions
- Common Table Expressions (CTEs)
- Subqueries
- Aggregate Functions
- Ranking Functions
- Self Joins

---

### 6. Python + SQLite Integration

A command-line reporting tool was developed using Python and SQLite.

The user provides:

- Report Type
- Start Date
- End Date

The application generates:

- Total Orders
- Total Revenue
- Unique Customers
- Top 3 Products
- Previous Period Revenue Comparison

The application also validates date inputs and handles database connection errors gracefully.

---

### 7. Edge Case Handling

The system includes validation tests for:

- Invalid Order IDs
- Invalid Discounts
- Zero Quantity Orders
- Future Order Dates

These tests ensure the robustness of the data pipeline.

---

# Project Structure

```
Assignment_08_Ecommerce_Analytics/

│
├── data/
│   ├── raw/
│   ├── dirty/
│   └── cleaned/
│
├── database/
│   └── ecommerce.db
│
├── output/
│   └── cleaning_report.txt
│
├── scripts/
│   ├── generate_data.py
│   ├── create_dirty_data.py
│   ├── clean_data.py
│   ├── load_database.py
│   ├── run_sql.py
│   ├── report_generator.py
│   └── edge_cases.py
│
├── sql/
│   ├── schema.sql
│   ├── basic_queries.sql
│   ├── intermediate_queries.sql
│   └── advanced_queries.sql
│
└── README.md
```

---

# Technologies Used

Programming Language

- Python 3

Database

- SQLite3

Python Libraries

- sqlite3
- pandas
- faker
- random
- pathlib
- datetime

SQL Concepts

- JOIN
- GROUP BY
- ORDER BY
- Aggregate Functions
- Window Functions
- DENSE_RANK
- NTILE
- LAG
- CTE
- Self Join
- Subqueries

---

# How to Run

## Step 1

Generate the raw datasets.

```bash
python scripts/generate_data.py
```

## Step 2

Generate dirty datasets.

```bash
python scripts/create_dirty_data.py
```

## Step 3

Clean the datasets.

```bash
python scripts/clean_data.py
```

## Step 4

Load cleaned data into SQLite.

```bash
python scripts/load_database.py
```

## Step 5

Execute all SQL analysis queries.

```bash
python scripts/run_sql.py
```

## Step 6

Generate analytics report.

```bash
python scripts/report_generator.py
```

## Step 7

Execute edge case tests.

```bash
python scripts/edge_cases.py
```

---

# Outputs Generated

The project produces:

- Cleaned CSV files
- SQLite Database
- Cleaning Report
- SQL Analytics Results
- Command Line Report
- Edge Case Test Results

---

# Learning Outcomes

Through this project, the following concepts were implemented and practiced:

- Synthetic Data Generation
- Data Cleaning
- Data Validation
- Relational Database Design
- SQL Analytics
- Window Functions
- Common Table Expressions
- Python and SQL Integration
- CLI Application Development
- Exception Handling
- Edge Case Testing

---

# Future Enhancements

Possible improvements include:

- Interactive dashboard using Streamlit
- Automated report generation
- Data visualization
- Export reports to PDF or Excel
- Scheduled report generation
- Support for PostgreSQL or MySQL
- REST API integration

---

# Conclusion

This project demonstrates the complete lifecycle of an e-commerce analytics system, starting from raw data generation to business reporting and validation. It integrates Python, SQL, and SQLite to build a practical analytics pipeline while implementing industry-relevant concepts such as data cleaning, relational databases, advanced SQL analytics, reporting, and testing.

The project serves as a comprehensive demonstration of data engineering and data analytics fundamentals.