
from dataclasses import dataclass, field

import pandas as pd

from src.utils.logger import get_logger


logger = get_logger("supply_chain.quality")

REQUIRED_COLUMNS = [
    "Order Id",
    "Order Item Id",
    "Order Customer Id",
    "order date (DateOrders)",
    "shipping date (DateOrders)",
    "Order Item Quantity",
    "Order Item Total",
]


@dataclass
class ValidationResult:
    is_valid: bool
    row_count: int
    column_count: int
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


def validate_orders_dataframe(df: pd.DataFrame) -> ValidationResult:
    """
    Validate the structure and essential data quality rules
    of the DataCo orders dataset.

    No personal data values are logged or displayed.
    """

    errors = []
    warnings = []

    row_count = len(df)
    column_count = len(df.columns)

    logger.info(
        "Starting data validation | Rows: %s | Columns: %s",
        row_count,
        column_count,
    )

    # 1. Empty dataset
    if df.empty:
        errors.append("Dataset is empty")

    # 2. Duplicate column names
    if df.columns.duplicated().any():
        errors.append("Duplicate column names detected")

    # 3. Required columns
    missing_columns = [
        column
        for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        errors.append(
            f"Missing required columns: {missing_columns}"
        )

    # Continue only if required columns exist
    if not missing_columns:

        # 4. Primary key null checks
        key_columns = ["Order Id", "Order Item Id"]

        for column in key_columns:
            null_count = int(df[column].isna().sum())

            if null_count > 0:
                errors.append(
                    f"{column} contains {null_count} null values"
                )

        # 5. Order item uniqueness
        duplicate_count = int(
            df["Order Item Id"].duplicated().sum()
        )

        if duplicate_count > 0:
            errors.append(
                f"Duplicate Order Item Id values: {duplicate_count}"
            )

    # 6. Final result
    result = ValidationResult(
        is_valid=len(errors) == 0,
        row_count=row_count,
        column_count=column_count,
        errors=errors,
        warnings=warnings,
    )

    if result.is_valid:
        logger.info(
            "Data validation passed | Rows: %s | Columns: %s",
            row_count,
            column_count,
        )
    else:
        for error in errors:
            logger.error("Data validation failed: %s", error)

    return result
