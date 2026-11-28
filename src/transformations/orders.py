
import re

import pandas as pd

from src.utils.logger import get_logger


logger = get_logger("supply_chain.transformations")


# Columns that are not required for analytical processing
# and should not be propagated downstream.
SENSITIVE_COLUMNS = {
    "customer_email",
    "customer_password",
    "customer_fname",
    "customer_lname",
    "customer_street",
    "customer_zipcode",
    "customer_city",
    "customer_state",
    "customer_country",
    "customer_id",
    "latitude",
    "longitude",
    "order_zipcode",
}


DATE_COLUMNS = {
    "order_date_dateorders",
    "shipping_date_dateorders",
}


NUMERIC_COLUMNS = {
    "days_for_shipping_real",
    "days_for_shipment_scheduled",
    "benefit_per_order",
    "sales_per_customer",
    "late_delivery_risk",
    "category_id",
    "department_id",
    "order_customer_id",
    "order_id",
    "order_item_cardprod_id",
    "order_item_discount",
    "order_item_discount_rate",
    "order_item_id",
    "order_item_product_price",
    "order_item_profit_ratio",
    "order_item_quantity",
    "sales",
    "order_item_total",
    "order_profit_per_order",
    "product_card_id",
    "product_category_id",
    "product_price",
    "product_status",
}


def normalize_column_name(column: str) -> str:
    """
    Convert a column name into lowercase snake_case.
    """

    normalized = re.sub(
        r"[^a-zA-Z0-9]+",
        "_",
        str(column),
    )

    normalized = normalized.strip("_").lower()

    return re.sub(r"_+", "_", normalized)


def transform_orders_dataframe(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Clean and standardize the orders DataFrame.

    The original DataFrame is never modified.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame")

    logger.info(
        "Starting orders transformation | Rows: %s | Columns: %s",
        len(df),
        len(df.columns),
    )

    transformed_df = df.copy()

    # Step 1: Normalize column names
    normalized_columns = [
        normalize_column_name(column)
        for column in transformed_df.columns
    ]

    if len(normalized_columns) != len(set(normalized_columns)):
        raise ValueError(
            "Duplicate column names detected after normalization"
        )

    transformed_df.columns = normalized_columns

    # Step 2: Clean string values
    for column in transformed_df.select_dtypes(
        include=["object", "string"]
    ).columns:

        transformed_df[column] = (
            transformed_df[column]
            .map(
                lambda value: value.strip()
                if isinstance(value, str)
                else value
            )
            .replace("", pd.NA)
        )

    # Step 3: Remove columns containing only null values
    empty_columns = [
        column
        for column in transformed_df.columns
        if transformed_df[column].isna().all()
    ]

    if empty_columns:
        transformed_df = transformed_df.drop(
            columns=empty_columns
        )

        logger.info(
            "Completely empty columns removed | Count: %s | Columns: %s",
            len(empty_columns),
            empty_columns,
        )

    # Step 4: Remove unnecessary sensitive columns
    columns_to_drop = [
        column
        for column in transformed_df.columns
        if column in SENSITIVE_COLUMNS
    ]

    transformed_df = transformed_df.drop(
        columns=columns_to_drop
    )

    if columns_to_drop:
        logger.info(
            "Sensitive columns excluded from output | Count: %s",
            len(columns_to_drop),
        )

    # Step 5: Convert date columns
    for column in DATE_COLUMNS.intersection(
        transformed_df.columns
    ):

        original_values = transformed_df[column]

        converted_values = pd.to_datetime(
            original_values,
            errors="coerce",
        )

        invalid_mask = (
            original_values.notna()
            & converted_values.isna()
        )

        if invalid_mask.any():
            raise ValueError(
                f"Invalid date values detected in column: {column}"
            )

        transformed_df[column] = converted_values

    # Step 6: Convert numeric columns
    for column in NUMERIC_COLUMNS.intersection(
        transformed_df.columns
    ):

        original_values = transformed_df[column]

        converted_values = pd.to_numeric(
            original_values,
            errors="coerce",
        )

        invalid_mask = (
            original_values.notna()
            & converted_values.isna()
        )

        if invalid_mask.any():
            raise ValueError(
                f"Invalid numeric values detected in column: {column}"
            )

        transformed_df[column] = converted_values

    logger.info(
        "Orders transformation completed | Rows: %s | Columns: %s",
        len(transformed_df),
        len(transformed_df.columns),
    )

    return transformed_df
