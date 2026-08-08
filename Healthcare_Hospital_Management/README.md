# 🏥 Healthcare Hospital Management - Data Engineering Project

## 📌 Overview
This project demonstrates an end-to-end **Data Engineering pipeline** built using **PySpark and Delta Lake on Databricks (Free Edition)**.

The pipeline processes raw healthcare data (patients, doctors, appointments, billing, treatments) and transforms it into structured, clean, and analytics-ready data using the **Medallion Architecture (Bronze → Silver → Gold)**.

---

## ⚙️ Tech Stack
- PySpark
- Databricks (Free Edition)
- Delta Lake
- SQL

---

## 🔄 Data Pipeline Flow
Raw CSV Data → Bronze → Silver → Gold → Insights


---

## 🥉 Bronze Layer (Raw Data)
- Ingested CSV files directly into Databricks
- No transformations applied
- Acts as the **source of truth**

Tables:
- patients
- doctors
- appointments
- billing
- treatments

---

## 🥈 Silver Layer (Data Cleaning & Transformation)
Performed:
- Removed duplicates
- Trimmed extra spaces
- Handled missing values
- Standardized columns

Clean tables created:
- silver.patients
- silver.doctors
- silver.appointments
- silver.billing
- silver.treatments

---

## 🥇 Gold Layer (Business KPIs)
Generated key insights:
- 👥 Total Patients
- 📅 Total Appointments
- 💰 Total Revenue

---

## 🔍 Audit & Validation
- Compared Bronze vs Silver record counts
- Ensured no data loss
- Validated pipeline correctness

---

## 📂 Project Structure
Healthcare_Hospital_Management/
│
├── data/
│ ├── patients.csv
│ ├── doctors.csv
│ ├── appointments.csv
│ ├── billing.csv
│ ├── treatments.csv
│
├── notebooks/
│ ├── 00_setup_config.py
│ ├── 01_ingest_bronze.py
│ ├── 02_silver_patients.py
│ ├── 03_silver_appointments.py
│ ├── 04_silver_billing.py
│ ├── 05_silver_treatments.py
│ ├── 06_silver_doctors.py
│ ├── 07_gold_kpis.py
│ ├── 08_audit_report.py
│
├── screenshots/
│ ├── 01.png
│ ├── 02.png
│ ├── 03.png
│ ├── 04.png
│ ├── 05.png
│ ├── 06.png
│ ├── 07.png
│ ├── 08.png
│ ├── 09.png
│ ├── 10.png
│ ├── 11.png
│
└── README.md

---

## ▶️ How to Run the Project

1. Upload CSV files to Databricks Volume
2. Run notebooks in order:
   - 00_setup_config
   - 01_ingest_bronze
   - 02–06_silver layer
   - 07_gold_kpis
   - 08_audit_report
3. Verify outputs in Gold and Audit tables

---

## 🚀 Key Learnings
- Built an end-to-end data pipeline using Medallion Architecture
- Performed real-world data cleaning using PySpark
- Created structured data layers (Bronze → Silver → Gold)
- Generated business insights from raw datasets
- Implemented audit checks for data validation

---

## 🎯 Conclusion
This project demonstrates how raw healthcare data can be transformed into reliable and meaningful insights using modern data engineering practices.

---

## 👩‍💻 Author
**Prachurya Nanda**  
Final Year CSE (IoT)  
Data Engineering Intern @ Celebal Technologies