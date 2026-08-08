# Databricks notebook source
from pyspark.sql import SparkSession
from pyspark.sql.functions import count, sum

spark = SparkSession.builder \
    .appName("Gold KPIs") \
    .getOrCreate()

print("Gold Layer Started")

# COMMAND ----------

# Read Silver Tables
patients_df = spark.table("silver.patients")
appointments_df = spark.table("silver.appointments")
billing_df = spark.table("silver.billing")

# COMMAND ----------

from pyspark.sql.functions import sum, col

# Calculate KPIs
total_patients = patients_df.count()

total_appointments = appointments_df.count()

# FIX: cast amount to number
total_revenue = billing_df \
    .withColumn("amount", col("amount").cast("double")) \
    .select(sum("amount")) \
    .collect()[0][0]

print("Total Patients:", total_patients)
print("Total Appointments:", total_appointments)
print("Total Revenue:", total_revenue)

# COMMAND ----------

# Create Gold Table
from pyspark.sql import Row

kpi_data = [Row(
    total_patients=total_patients,
    total_appointments=total_appointments,
    total_revenue=total_revenue
)]

kpi_df = spark.createDataFrame(kpi_data)

kpi_df.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable("gold.kpis")

print("Gold Table Created")

# COMMAND ----------

# Verify Gold Table
spark.sql("SELECT * FROM gold.kpis").display()

# COMMAND ----------

