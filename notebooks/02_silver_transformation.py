# Databricks notebook source
from pyspark.sql import functions as F

bronze_table = "supply_chain.bronze.orders_raw"
silver_table = "supply_chain.silver.orders_clean"

df_bronze = spark.table(bronze_table)

# COMMAND ----------

# Remove rows missing essential business identifiers
df_silver = df_bronze.filter(
    F.col("order_id").isNotNull()
    & F.col("order_customer_id").isNotNull()
    & F.col("order_item_id").isNotNull()
)

# COMMAND ----------

df_silver = (
    df_silver
    .withColumn(
        "order_date",
        F.to_timestamp(
            F.col("order_date_dateorders"),
            "M/d/yyyy H:mm"
        ).cast("date")
    )
    .withColumn(
        "shipping_date",
        F.to_timestamp(
            F.col("shipping_date_dateorders"),
            "M/d/yyyy H:mm"
        ).cast("date")
    )
)

# COMMAND ----------

# Add a data quality indicator
df_silver = df_silver.withColumn(
    "is_valid_shipping_date",
    F.col("shipping_date").isNotNull()
    & F.col("order_date").isNotNull()
    & (F.col("shipping_date") >= F.col("order_date"))
)

# COMMAND ----------

# Save Silver as a Delta table
(
    df_silver.write
    .format("delta")
    .mode("overwrite")
    .saveAsTable(silver_table)
)

print("Silver rows:", df_silver.count())
print("Silver columns:", len(df_silver.columns))

# COMMAND ----------

# MAGIC %md
# MAGIC # **Data Quality checks**

# COMMAND ----------

from pyspark.sql import functions as F

df_silver = spark.table("supply_chain.silver.orders_clean")

df_silver.select(
    F.count("*").alias("total_rows"),
    F.countDistinct("order_id").alias("distinct_orders"),
    F.sum(
        F.when(F.col("order_id").isNull(), 1).otherwise(0)
    ).alias("null_order_ids"),
    F.sum(
        F.when(~F.col("is_valid_shipping_date"), 1).otherwise(0)
    ).alias("invalid_shipping_dates"),
    F.sum(
        F.when(F.col("order_date").isNull(), 1).otherwise(0)
    ).alias("null_order_dates"),
    F.sum(
        F.when(F.col("shipping_date").isNull(), 1).otherwise(0)
    ).alias("null_shipping_dates")
).show(truncate=False)