# Celebal Technologies Internship

This repository contains my internship assignments completed as part of the **Celebal Technologies Internship Program**. Each assignment demonstrates practical applications of Python, SQL, data analysis, and database management concepts.

---

## Repository Structure

### Assignment 01 – Basic Data Exploration & Cleaning with Pandas

**Topics Covered**

* Data loading and inspection
* Handling missing values
* Data cleaning
* Data preprocessing
* Exploratory Data Analysis (EDA)

**Files**

* `assignment_01.ipynb`
* `ecommerce_dataset_cleaned.csv`
* `README.md`

---

### Assignment 02 – SQL Database Projects

#### Project A - Superstore Sales Analysis

**Topics Covered**

* SQL Queries
* Aggregation
* Filtering
* Group By
* Business Insights
* MySQL Analysis

**Files**

* `ecommerce_sales.sql`
* `SQL_Analysis.ipynb`
* `BUSINESS INSIGHTS.txt`
* `README.md`

---

#### Project B – E-Commerce Sales Database

**Topics Covered**

* Database Design
* SQL Queries
* Joins
* Aggregation
* CASE Statements
* Transactions
* ACID Properties

**Files**

* `ecommerce_database.sql`
* `WordFile.ipynb`
* `README.md`

---

### Assignment 03 – Advanced SQL Analysis using Superstore Dataset

**Topics Covered**

* Subqueries
* Correlated Subqueries
* Common Table Expressions (CTEs)
* Window Functions
* ROW_NUMBER() and RANK()
* JOIN Operations
* Business Analysis using SQL
* Customer Sales Insights

**Files**

* `Raw Superstore.csv`
* `advanced_superstore.sql`
* `Advanced_Superstore_notebook.ipynb`
* `Brief_Insights.txt`
* `README.md`

---

### Assignment 04 – Azure Cloud Fundamentals and Data Pipeline using Azure Data Factory

**Topics Covered**

* Azure Cloud Fundamentals
* Azure Resource Group
* Azure Storage Account
* Azure Blob Storage
* Azure Data Factory (ADF)
* Linked Service Configuration
* Source & Destination Datasets
* Get Metadata Activity
* Copy Data Activity
* Pipeline Validation & Execution
* IAM (Access Control)

**Files**

* `Azure Cloud Fundamentals and Data Pipeline.md`
* `README.md`
* `Screenshots/`

---

### Assignment 05 – Spark Fundamentals and Data Processing using PySpark

**Topics Covered**

* Apache Spark Fundamentals
* MapReduce vs Spark
* Spark DataFrames
* DataFrame Immutability
* Data Cleaning
* Filtering & Transformations
* Aggregation Functions
* GroupBy Operations
* Shuffle (Wide Transformations)
* Schema Modification
* Data Processing Pipeline

**Files**

* `spark_assignment.ipynb`
* `brief_insights.txt`
* `README.md`
* `Screenshots/`

---

##  Assignment 06 – Apache Spark Fundamentals

 **Topics Covered**

- Apache Spark Architecture
- Driver, Cluster Manager & Executors
- Lazy Evaluation
- Directed Acyclic Graph (DAG)
- CSV and Parquet File Handling
- Predicate Pushdown
- DataFrame Transformations & Actions
- Column Selection and Filtering
- Renaming Columns and Type Casting
- Client Mode vs Cluster Mode
- Spark Fault Tolerance

**Files**

* `Spark_Assignment_week_6.ipynb` –
* `README.md` – 
* `Brief_Insights.txt` 

---

## Assignment 07 – Delta Lake MERGE Implementation using Databricks

**Topics Covered**

- Introduction to Delta Lake
- Databricks Workspace and Delta Tables
- Data Loading using PySpark
- Exploratory Data Analysis (EDA)
- Data Cleaning
- Handling Missing Values
- Duplicate Record Validation
- Column Renaming and Data Type Conversion
- Incremental Data Processing
- Delta Lake MERGE Operation
- Slowly Changing Dimension (SCD Type 1)
- Data Validation

**Files**

* `delta_scd_assignment.ipynb`
* `customer_master.csv`
* `customer_incremental.csv`
* `Brief_Insights.txt`
* `README.md`
* `Screenshots/`

---

## Assignment 08 – E-Commerce Analytics System (End-to-End Project)

**Topics Covered**

- Synthetic Data Generation using Python
- Dirty Data Simulation
- Data Cleaning & Validation
- SQLite Database Design
- SQL Analytics (Basic, Intermediate, Advanced)
- Window Functions & CTEs
- Cohort Analysis
- Python + SQLite Integration
- CLI-based Reporting Tool
- Edge Case Handling & Testing

**Key Features**

- Generated realistic e-commerce datasets
- Introduced real-world data inconsistencies
- Cleaned and validated datasets
- Built relational database using SQLite
- Implemented **16 SQL analytical queries**
- Developed CLI tool for business reporting
- Implemented edge case validation

**SQL Analysis Includes**

- Revenue Analysis
- Customer Insights
- Product Performance
- Return Analysis
- Cohort Analysis
- Ranking & Segmentation

**Python Reporting Tool**

- Accepts user input (date range)
- Generates:
  - Total Orders
  - Total Revenue
  - Unique Customers
  - Top 3 Products
  - Previous Period Comparison

**Edge Case Handling**

- Invalid Order IDs
- Invalid Discounts
- Zero Quantity
- Future Dates

**Files**

- `scripts/`
  - `generate_data.py`
  - `create_dirty_data.py`
  - `clean_data.py`
  - `load_database.py`
  - `run_sql.py`
  - `report_generator.py`
  - `edge_cases.py`
- `sql/`
  - `schema.sql`
  - `basic_queries.sql`
  - `intermediate_queries.sql`
  - `advanced_queries.sql`
- `database/ecommerce.db`
- `output/cleaning_report.txt`
- `data/` (raw, dirty, cleaned)
- `README.md`

---

## Project – Healthcare Data Engineering Pipeline (Databricks)

**Topics Covered**

- Medallion architecture (Bronze, Silver, Gold)  
- Data ingestion using PySpark  
- Data cleaning and transformation  
- Delta tables  
- KPI generation  
- Data validation and audit  

**Pipeline Flow**

Raw CSV → Bronze → Silver → Gold → Insights  

**Key Features**

- End-to-end data pipeline implementation  
- Data cleaning and standardization  
- KPI generation (patients, appointments, revenue)  
- Audit checks for data validation  

**Files**

- `notebooks/`
  - `00_setup_config.py`
  - `01_ingest_bronze.py`
  - `02_silver_patients.py`
  - `03_silver_appointments.py`
  - `04_silver_billing.py`
  - `05_silver_treatments.py`
  - `06_silver_doctors.py`
  - `07_gold_kpis.py`
  - `08_audit_report.py`

- `data/`
  - `patients.csv`
  - `doctors.csv`
  - `appointments.csv`
  - `billing.csv`
  - `treatments.csv`

- `screenshots/`
  - `01.png`
  - `02.png`
  - `03.png`
  - `04.png`
  - `05.png`
  - `06.png`
  - `07.png`
  - `08.png`
  - `09.png`
  - `10.png`
  - `11.png`

- `README.md`

---


## Technologies Used

- Python
- Pandas
- MySQL
- SQLite
- Apache Spark (PySpark)
- Delta Lake
- Microsoft Azure
- Azure Data Factory (ADF)
- Databricks
- Jupyter Notebook
- VS Code
- Git & GitHub

---


## Author

**Prachurya Nanda**
 
Final Year CSE (IoT)  
Data Engineering Intern at Celebal Technologies
