# Databricks notebook source
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, trim

spark = SparkSession.builder \
    .appName("Silver Doctors") \
    .getOrCreate()

print("Silver Doctors Started")

# COMMAND ----------

# Read Bronze Data
doctors_df = spark.table("bronze.doctors")

doctors_df.show(5)

# COMMAND ----------

# Check Doctors Schema
doctors_df.columns

# COMMAND ----------

# Data Cleaning
clean_doctors_df = doctors_df \
    .dropDuplicates() \
    .withColumn("first_name", trim(col("first_name"))) \
    .withColumn("last_name", trim(col("last_name"))) \
    .withColumn("specialization", trim(col("specialization"))) \
    .withColumn("hospital_branch", trim(col("hospital_branch"))) \
    .withColumn("email", trim(col("email")))

# COMMAND ----------

# Save Silver Table
clean_doctors_df.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable("silver.doctors")

print("Silver Doctors Table Created")

# COMMAND ----------

# Check Silver Table 
spark.sql("SELECT * FROM silver.doctors").show(5)

# COMMAND ----------

