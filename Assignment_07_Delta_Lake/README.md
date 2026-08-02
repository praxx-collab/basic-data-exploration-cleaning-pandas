# Delta Lake MERGE Implementation using Databricks

This repository contains **Assignment 07** completed as part of the **Celebal Technologies Data Engineer Internship Program**.

The assignment demonstrates incremental data processing using **Delta Lake** in **Databricks** with **PySpark**, including data loading, cleaning, Delta table creation, MERGE operations, and validation.

---

# Objective

To implement Delta Lake MERGE operations by:

- Loading a dataset into a Delta Table.
- Performing basic data cleaning.
- Creating an incremental dataset.
- Updating existing records.
- Inserting new records.
- Validating the final output.

---

# Dataset

**Dataset Name:** Sample - Superstore

| Description | Value |
|------------|------:|
| Total Records | 9994 |
| Total Columns | 21 |

---

# Technologies Used

- Databricks
- Apache Spark
- PySpark
- Delta Lake
- Python

---

# Project Structure

```
delta-lake-assignment/
│
├── data/
│   ├── customer_master.csv
│   └── customer_incremental.csv
│
├── notebooks/
│   └── delta_scd_assignment.ipynb
│
├── screenshots/
│   ├── data_loading/
│   ├── data_cleaning/
│   ├── scd1/
│   ├── scd2/
│   ├── validation/
│   └── final_output/
│
├── report/
│   └── Brief_Insights.txt
│
└── README.md
```

---

# Assignment Workflow

### 1. Data Loading
- Uploaded the Superstore dataset to Databricks.
- Loaded the dataset into a PySpark DataFrame.

### 2. Data Exploration
- Displayed sample records.
- Examined the dataset schema.
- Counted rows and columns.
- Displayed summary statistics.

### 3. Data Cleaning
- Checked for missing values.
- Checked duplicate records.
- Removed duplicate rows.
- Renamed columns by replacing spaces and hyphens with underscores.
- Converted numeric columns (`Sales`, `Quantity`, and `Discount`) to appropriate data types.

### 4. Delta Table Creation
- Created the master Delta table named **superstore_master**.

### 5. Incremental Data Creation
- Created a second dataset containing:
  - One existing record (UPDATE)
  - One new record (INSERT)

### 6. MERGE Operation
- Updated existing records.
- Inserted new records into the master Delta table using the Delta Lake **MERGE** command.

### 7. Validation
- Verified the updated record.
- Verified the inserted record.
- Checked the final record count.

---

# Results

| Description | Value |
|------------|------:|
| Original Records | 9994 |
| Final Records After MERGE | 9995 |
| Missing Values | 0 |
| Duplicate Records | 0 |

---

# Key Learnings

- Understanding Delta Lake architecture.
- Creating and managing Delta Tables.
- Working with incremental datasets.
- Implementing MERGE operations.
- Understanding Slowly Changing Dimension (SCD Type 1).
- Validating incremental data processing workflows.

---

# Repository Contents

- **Notebook** containing the complete implementation.
- **Master dataset** after data cleaning.
- **Incremental dataset** for MERGE operations.
- **Screenshots** of each implementation step.
- **Brief Insights** summarizing the assignment.

---
