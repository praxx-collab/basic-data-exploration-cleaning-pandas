# Databricks notebook source
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Healthcare Hospital Management") \
    .getOrCreate()

print("Spark Session Created Successfully!")

# COMMAND ----------

# Project Configuration

PROJECT_NAME = "Healthcare Hospital Management"

DATA_PATH = "/Volumes/workspace/default/healthcare_data/"

BRONZE_DB = "bronze"

SILVER_DB = "silver"

GOLD_DB = "gold"

print("Project Configuration Loaded Successfully!")

# COMMAND ----------

# ===========================================
# Create Medallion Schemas
# ===========================================

spark.sql("CREATE SCHEMA IF NOT EXISTS bronze")
spark.sql("CREATE SCHEMA IF NOT EXISTS silver")
spark.sql("CREATE SCHEMA IF NOT EXISTS gold")

print("Schemas created successfully!")

# COMMAND ----------

spark.sql("SHOW SCHEMAS").show(truncate=False)