# Databricks notebook source
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder \
    .appName("Silver Billing") \
    .getOrCreate()

print("Silver Billing Started")

# COMMAND ----------

# Read Bronze Data
billing_df = spark.table("bronze.billing")

billing_df.show(5)

# COMMAND ----------

# Check Billing Schema 
billing_df.columns

# COMMAND ----------

# Data Cleaning
from pyspark.sql.functions import col, trim

clean_billing_df = billing_df \
    .dropDuplicates() \
    .withColumn("payment_status", trim(col("payment_status"))) \
    .withColumn("payment_method", trim(col("payment_method")))

# COMMAND ----------

# Save Silver Table
clean_billing_df.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable("silver.billing")

print("Silver Billing Table Created")

# COMMAND ----------

# Check Silver Table 
spark.sql("SELECT * FROM silver.billing").show(5)

# COMMAND ----------

