# Databricks notebook source
from pyspark.sql import functions as F

silver_table = "supply_chain.silver.orders_clean"
gold_table = "supply_chain.gold.order_item_analytics"

df_silver = spark.table(silver_table)

df_gold = df_silver.select(
    "order_id",
    "order_item_id",
    "order_customer_id",
    "order_date",
    "shipping_date",
    "shipping_mode",
    "delivery_status",
    "late_delivery_risk",
    "customer_segment",
    "order_country",
    "order_region",
    "order_city",
    "department_name",
    "category_name",
    "product_name",
    "order_item_quantity",
    "order_item_product_price",
    "order_item_discount",
    "order_item_discount_rate",
    "order_item_total",
    "order_profit_per_order",
    "days_for_shipping_real",
    "days_for_shipment_scheduled",
    "is_valid_shipping_date"
)

# COMMAND ----------

# Add delivery performance metrics
df_gold = (
    df_gold
    .withColumn(
        "actual_shipping_days",
        F.datediff("shipping_date", "order_date")
    )
    .withColumn(
        "shipping_delay_days",
        F.col("days_for_shipping_real")
        - F.col("days_for_shipment_scheduled")
    )
    .withColumn(
        "is_late_delivery",
        F.when(F.col("delivery_status") == "Late delivery", 1)
         .otherwise(0)
    )
)

# COMMAND ----------

# Save Gold as a Delta table
(
    df_gold.write
    .format("delta")
    .mode("overwrite")
    .saveAsTable(gold_table)
)

# COMMAND ----------

print("Gold rows:", df_gold.count())
print("Gold columns:", len(df_gold.columns))
print("Gold table created:", gold_table)

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC     COUNT(*) AS total_order_items,
# MAGIC     COUNT(DISTINCT order_id) AS distinct_orders,
# MAGIC     SUM(order_item_total) AS total_sales,
# MAGIC     SUM(order_profit_per_order) AS total_profit,
# MAGIC     SUM(is_late_delivery) AS late_delivery_items
# MAGIC FROM supply_chain.gold.order_item_analytics;