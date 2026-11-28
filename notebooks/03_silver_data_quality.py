# Databricks notebook source
from pyspark.sql import functions as F


# 1. Read the existing Silver Delta table
silver_df = spark.table("supply_chain.silver.orders_clean")

# COMMAND ----------

# 2. Required columns
required_columns = [
    "order_item_quantity",
    "order_item_product_price",
    "order_item_total",
    "days_for_shipping_real",
    "days_for_shipment_scheduled",
    "late_delivery_risk",
    "order_date",
    "shipping_date",
    "delivery_status",
    "shipping_mode",
    "order_status",
]

# Verify that all required columns exist
missing_columns = [
    column for column in required_columns
    if column not in silver_df.columns
]

if missing_columns:
    raise ValueError(f"Missing columns: {missing_columns}")



# COMMAND ----------

# 3. Define Business Rules
required_null_condition = F.lit(False)

for column in required_columns:
    required_null_condition = (
        required_null_condition | F.col(column).isNull()
    )


rules = [
    (
        "required_fields_not_null",
        required_null_condition,
        "Required fields must not contain NULL",
    ),
    (
        "quantity_positive",
        F.col("order_item_quantity").isNull()
        | (F.col("order_item_quantity") <= 0),
        "quantity > 0",
    ),
    (
        "product_price_non_negative",
        F.col("order_item_product_price").isNull()
        | (F.col("order_item_product_price") < 0),
        "product price >= 0",
    ),
    (
        "order_total_non_negative",
        F.col("order_item_total").isNull()
        | (F.col("order_item_total") < 0),
        "order total >= 0",
    ),
    (
        "actual_shipping_days_non_negative",
        F.col("days_for_shipping_real").isNull()
        | (F.col("days_for_shipping_real") < 0),
        "actual shipping days >= 0",
    ),
    (
        "scheduled_shipping_days_non_negative",
        F.col("days_for_shipment_scheduled").isNull()
        | (F.col("days_for_shipment_scheduled") < 0),
        "scheduled shipping days >= 0",
    ),
    (
        "late_delivery_risk_valid",
        F.col("late_delivery_risk").isNull()
        | (~F.col("late_delivery_risk").isin(0, 1)),
        "late delivery risk in {0, 1}",
    ),
    (
        "shipping_date_valid",
        F.col("shipping_date").isNull()
        | F.col("order_date").isNull()
        | (F.col("shipping_date") < F.col("order_date")),
        "shipping date >= order date",
    ),
    (
        "delivery_status_valid",
        F.col("delivery_status").isNull()
        | (~F.col("delivery_status").isin(
            "Late delivery",
            "Advance shipping",
            "Shipping on time",
            "Shipping canceled",
        )),
        "recognized delivery status",
    ),
    (
        "shipping_mode_valid",
        F.col("shipping_mode").isNull()
        | (~F.col("shipping_mode").isin(
            "Standard Class",
            "Second Class",
            "First Class",
            "Same Day",
        )),
        "recognized shipping mode",
    ),
    (
        "order_status_valid",
        F.col("order_status").isNull()
        | (~F.col("order_status").isin(
            "COMPLETE",
            "PENDING_PAYMENT",
            "PROCESSING",
            "PENDING",
            "CLOSED",
            "ON_HOLD",
            "SUSPECTED_FRAUD",
            "CANCELED",
            "PAYMENT_REVIEW",
        )),
        "recognized order status",
    ),
]


# COMMAND ----------

# 4. Evaluate all rules in one Spark aggregation
aggregations = [
    F.sum(
        F.when(condition, 1).otherwise(0)
    ).cast("long").alias(rule_name)
    for rule_name, condition, expected in rules
]

failed_counts = silver_df.agg(*aggregations).first()

# COMMAND ----------

# 5. Build the Data Quality Report
report_rows = []

for rule_name, condition, expected in rules:
    failed_count = int(failed_counts[rule_name] or 0)

    report_rows.append((
        rule_name,
        failed_count == 0,
        failed_count,
        expected,
    ))

quality_report = spark.createDataFrame(
    report_rows,
    schema="""
        rule_name STRING,
        passed BOOLEAN,
        failed_count LONG,
        expected STRING
    """
)


# COMMAND ----------

# 6. Display results
row_count = silver_df.count()
failed_rules_count = sum(
    1 for row in report_rows if row[1] is False
)

print("========== SILVER DATA QUALITY REPORT ==========")
print("TABLE: supply_chain.silver.orders_clean")
print("ROWS:", row_count)
print("TOTAL RULES:", len(report_rows))
print("FAILED RULES:", failed_rules_count)
print("STATUS:", "PASS" if failed_rules_count == 0 else "FAIL")

display(quality_report.orderBy("rule_name"))


# COMMAND ----------

# MAGIC %md
# MAGIC # **Monitoring Schema & Delta Tables**

# COMMAND ----------


from datetime import datetime, timezone
from uuid import uuid4

# Monitoring schema
spark.sql("""
CREATE SCHEMA IF NOT EXISTS supply_chain.monitoring
""")

# Unique execution information
run_id = str(uuid4())
execution_timestamp = datetime.now(timezone.utc)

table_name = "supply_chain.silver.orders_clean"

# Calculate run summary
row_count = silver_df.count()
total_rules = len(report_rows)

passed_rules = sum(
    1 for rule in report_rows if rule[1]
)

failed_rules = total_rules - passed_rules

overall_status = (
    "PASS" if failed_rules == 0 else "FAIL"
)

print("RUN ID:", run_id)
print("ROWS:", row_count)
print("TOTAL RULES:", total_rules)
print("PASSED RULES:", passed_rules)
print("FAILED RULES:", failed_rules)
print("STATUS:", overall_status)


# COMMAND ----------

# Quality Gate: stop the pipeline if any rule fails
if failed_rules > 0:
    raise RuntimeError(
        f"DATA QUALITY FAILED: {failed_rules} rules failed. "
        "Gold Analytics will not be executed."
    )

print("DATA QUALITY GATE: PASSED")

# COMMAND ----------


summary_schema = """
    run_id STRING,
    execution_timestamp TIMESTAMP,
    table_name STRING,
    row_count LONG,
    total_rules INT,
    passed_rules INT,
    failed_rules INT,
    overall_status STRING
"""

summary_data = [(
    run_id,
    execution_timestamp,
    table_name,
    row_count,
    total_rules,
    passed_rules,
    failed_rules,
    overall_status
)]

run_summary_df = spark.createDataFrame(
    summary_data,
    schema=summary_schema
)

run_summary_df.write \
    .format("delta") \
    .mode("append") \
    .saveAsTable("supply_chain.monitoring.data_quality_runs")

print("RUN SUMMARY SAVED SUCCESSFULLY")


# COMMAND ----------


rule_schema = """
    run_id STRING,
    execution_timestamp TIMESTAMP,
    table_name STRING,
    rule_name STRING,
    passed BOOLEAN,
    failed_count LONG,
    expected STRING
"""

rule_results_data = [
    (
        run_id,
        execution_timestamp,
        table_name,
        rule_name,
        passed,
        failed_count,
        expected
    )
    for rule_name, passed, failed_count, expected in report_rows
]

rule_results_df = spark.createDataFrame(
    rule_results_data,
    schema=rule_schema
)

rule_results_df.write \
    .format("delta") \
    .mode("append") \
    .saveAsTable(
        "supply_chain.monitoring.data_quality_rule_results"
    )

print("RULE RESULTS SAVED SUCCESSFULLY")
