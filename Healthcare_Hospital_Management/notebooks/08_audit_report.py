# Databricks notebook source
print("Audit Report Started")

# COMMAND ----------

# Count Records
bronze_patients = spark.table("bronze.patients").count()
silver_patients = spark.table("silver.patients").count()

bronze_appointments = spark.table("bronze.appointments").count()
silver_appointments = spark.table("silver.appointments").count()

bronze_billing = spark.table("bronze.billing").count()
silver_billing = spark.table("silver.billing").count()

print("Patients:", bronze_patients, silver_patients)
print("Appointments:", bronze_appointments, silver_appointments)
print("Billing:", bronze_billing, silver_billing)

# COMMAND ----------

# Create Audit Table
from pyspark.sql import Row

audit_data = [
    Row(table="patients", bronze=bronze_patients, silver=silver_patients),
    Row(table="appointments", bronze=bronze_appointments, silver=silver_appointments),
    Row(table="billing", bronze=bronze_billing, silver=silver_billing)
]

audit_df = spark.createDataFrame(audit_data)

audit_df.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable("gold.audit_report")

print("Audit Table Created")

# COMMAND ----------

# Verify Audit Table
spark.sql("SELECT * FROM gold.audit_report").show()

# COMMAND ----------

