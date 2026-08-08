# Databricks notebook source
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, trim

spark = SparkSession.builder \
    .appName("Silver Treatments") \
    .getOrCreate()

print("Silver Treatments Started")

# COMMAND ----------

# Read Bronze Data
treatments_df = spark.table("bronze.treatments")

treatments_df.show(5)

# COMMAND ----------

# Check Treatments Schema
treatments_df.columns

# COMMAND ----------

# Data Cleaning
from pyspark.sql.functions import col, trim

clean_treatments_df = treatments_df \
    .dropDuplicates() \
    .withColumn("treatment_type", trim(col("treatment_type"))) \
    .withColumn("description", trim(col("description")))

# COMMAND ----------

# Save Silver Table
clean_treatments_df.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable("silver.treatments")

print("Silver Treatments Table Created")

# COMMAND ----------

# Check Silver Table 
spark.sql("SELECT * FROM silver.treatments").show(5)

# COMMAND ----------

