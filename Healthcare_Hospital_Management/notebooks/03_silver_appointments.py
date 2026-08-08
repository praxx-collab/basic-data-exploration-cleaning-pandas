# Databricks notebook source
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, trim

spark = SparkSession.builder \
    .appName("Silver Appointments") \
    .getOrCreate()

print("Silver Appointments Started")

# COMMAND ----------

# Read Bronze Data
appointments_df = spark.table("bronze.appointments")

appointments_df.show(5)

# COMMAND ----------

# Check Appointments Schema 
appointments_df.columns

# COMMAND ----------

# Data Cleaning
from pyspark.sql.functions import col, trim

clean_appointments_df = appointments_df \
    .dropDuplicates() \
    .withColumn("status", trim(col("status"))) \
    .withColumn("reason_for_visit", trim(col("reason_for_visit")))

# COMMAND ----------

# Save Silver Table
clean_appointments_df.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable("silver.appointments")

print("Silver Appointments Table Created")

# COMMAND ----------

# Check Silver Table
spark.sql("SELECT * FROM silver.appointments").show(5)

# COMMAND ----------

