# Databricks notebook source
# ===========================================
# Create Spark Session
# ===========================================

from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Bronze Layer Ingestion") \
    .getOrCreate()

print("Bronze Notebook Started")

# COMMAND ----------

# ===========================================
# Data Path
# ===========================================

VOLUME_PATH = "/Volumes/workspace/default/healthcare_data"

print(VOLUME_PATH)

# COMMAND ----------

# ===========================================
# Read Patients CSV
# ===========================================

patients_df = spark.read.format("csv") \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .load(f"{VOLUME_PATH}/patients.csv")

patients_df.show(5)

# COMMAND ----------

patients_df.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable("bronze.patients")

print("Patients Bronze Table Created")

# COMMAND ----------

spark.sql("SELECT * FROM bronze.patients").show(5)

# COMMAND ----------

# ===========================================
# Bronze Ingestion for All CSV Files
# ===========================================

datasets = [
    "patients",
    "doctors",
    "appointments",
    "billing",
    "treatments"
]

for dataset in datasets:

    print(f"Loading {dataset}.csv...")

    df = spark.read.format("csv") \
        .option("header", "true") \
        .option("inferSchema", "true") \
        .load(f"{VOLUME_PATH}/{dataset}.csv")

    df.write \
        .format("delta") \
        .mode("overwrite") \
        .saveAsTable(f"bronze.{dataset}")

    print(f"bronze.{dataset} created successfully.\n")

# COMMAND ----------

spark.sql("SHOW TABLES IN bronze").show(truncate=False)

# COMMAND ----------

spark.sql("SELECT * FROM bronze.doctors").show(5)

# COMMAND ----------

