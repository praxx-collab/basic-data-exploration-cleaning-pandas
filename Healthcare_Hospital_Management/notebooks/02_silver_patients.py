# Databricks notebook source
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, trim, upper

spark = SparkSession.builder \
    .appName("Silver Patients") \
    .getOrCreate()

print("Silver Patients Started")

# COMMAND ----------

# Read Bronze Data
patients_df = spark.table("bronze.patients")

patients_df.show(5)

# COMMAND ----------

# Check Patient Schema
patients_df.columns

# COMMAND ----------

# Data Cleaning
from pyspark.sql.functions import col, trim, upper

clean_patients_df = patients_df \
    .dropDuplicates() \
    .withColumn("first_name", trim(col("first_name"))) \
    .withColumn("last_name", trim(col("last_name"))) \
    .withColumn("gender", upper(col("gender"))) \
    .withColumn("email", trim(col("email")))

# COMMAND ----------

# Save to Silver 
clean_patients_df.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable("silver.patients")

print("Silver Patients Table Created")

# COMMAND ----------

# Check Silver Table
spark.sql("SELECT * FROM silver.patients").show(5)

# COMMAND ----------

