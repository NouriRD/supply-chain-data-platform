# Databricks notebook source
from pyspark.sql import functions as F

source_path = "/Volumes/supply_chain/landing/raw_files/DataCoSupplyChainDataset.csv"

df = (
    spark.read
    .format("csv")
    .option("header", "true")
    .option("inferSchema", "true")
    .option("mode", "PERMISSIVE")
    .load(source_path)
)

print("Rows:", df.count())
print("Columns:", len(df.columns))

display(df.limit(10))

# COMMAND ----------

import re

# Clean column names before writing to Delta
clean_names = [
    re.sub(r"[^a-zA-Z0-9_]", "_", c.strip().lower())
    for c in df.columns
]

# Remove repeated underscores
clean_names = [
    re.sub(r"_+", "_", c).strip("_")
    for c in clean_names
]

# Check for duplicate names
if len(clean_names) != len(set(clean_names)):
    raise ValueError("Duplicate column names found after cleaning")

df_bronze = df.toDF(*clean_names)

print("Rows:", df_bronze.count())
print("Columns:", len(df_bronze.columns))
print("Example columns:", df_bronze.columns[:10])

# COMMAND ----------

# Save as Delta table
bronze_table = "supply_chain.bronze.orders_raw"

(
    df_bronze.write
    .format("delta")
    .mode("overwrite")
    .saveAsTable(bronze_table)
)

print("Bronze table created successfully:", bronze_table)

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT COUNT(*) AS total_rows
# MAGIC FROM supply_chain.bronze.orders_raw;