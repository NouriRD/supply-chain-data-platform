
from dataclasses import dataclass

import pandas as pd


@dataclass
class RuleResult:
    rule_name: str
    passed: bool
    failed_count: int
    message: str


@dataclass
class QualityReport:
    row_count: int
    results: list[RuleResult]

    @property
    def is_valid(self) -> bool:
        return all(result.passed for result in self.results)

    @property
    def failed_rules(self) -> list[RuleResult]:
        return [
            result for result in self.results
            if not result.passed
        ]


def _evaluate_rule(
    df: pd.DataFrame,
    rule_name: str,
    column: str,
    invalid_mask: pd.Series,
    expected: str,
) -> RuleResult:

    failed_count = int(invalid_mask.sum())

    return RuleResult(
        rule_name=rule_name,
        passed=failed_count == 0,
        failed_count=failed_count,
        message=(
            f"Expected {expected}"
            if failed_count == 0
            else f"{failed_count} invalid rows: expected {expected}"
        ),
    )


def validate_business_rules(
    df: pd.DataFrame,
) -> QualityReport:

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame")

    if df.empty:
        raise ValueError("Cannot validate an empty DataFrame")

    required_columns = [
        "order_item_quantity",
        "order_item_product_price",
        "order_item_total",
        "days_for_shipping_real",
        "days_for_shipment_scheduled",
        "late_delivery_risk",
        "order_date_dateorders",
        "shipping_date_dateorders",
        "delivery_status",
        "shipping_mode",
        "order_status",
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    results = []

    # 1. Required fields must not contain NULL values.
    null_mask = df[required_columns].isna().any(axis=1)

    results.append(
        RuleResult(
            rule_name="required_fields_not_null",
            passed=not null_mask.any(),
            failed_count=int(null_mask.sum()),
            message="Required fields must not contain NULL values",
        )
    )

    # 2. Quantity must be greater than zero.
    results.append(_evaluate_rule(
        df,
        "quantity_positive",
        "order_item_quantity",
        df["order_item_quantity"].isna()
        | (df["order_item_quantity"] <= 0),
        "quantity > 0",
    ))

    # 3. Product price must be non-negative.
    results.append(_evaluate_rule(
        df,
        "product_price_non_negative",
        "order_item_product_price",
        df["order_item_product_price"].isna()
        | (df["order_item_product_price"] < 0),
        "product price >= 0",
    ))

    # 4. Order total must be non-negative.
    results.append(_evaluate_rule(
        df,
        "order_total_non_negative",
        "order_item_total",
        df["order_item_total"].isna()
        | (df["order_item_total"] < 0),
        "order total >= 0",
    ))

    # 5. Actual shipping days must be non-negative.
    results.append(_evaluate_rule(
        df,
        "actual_shipping_days_non_negative",
        "days_for_shipping_real",
        df["days_for_shipping_real"].isna()
        | (df["days_for_shipping_real"] < 0),
        "actual shipping days >= 0",
    ))

    # 6. Scheduled shipping days must be non-negative.
    results.append(_evaluate_rule(
        df,
        "scheduled_shipping_days_non_negative",
        "days_for_shipment_scheduled",
        df["days_for_shipment_scheduled"].isna()
        | (df["days_for_shipment_scheduled"] < 0),
        "scheduled shipping days >= 0",
    ))

    # 7. Late delivery risk must be 0 or 1.
    results.append(_evaluate_rule(
        df,
        "late_delivery_risk_valid",
        "late_delivery_risk",
        ~df["late_delivery_risk"].isin([0, 1]),
        "late delivery risk in {0, 1}",
    ))

    # 8. Shipping date must not be before order date.
    results.append(_evaluate_rule(
        df,
        "shipping_date_valid",
        "shipping_date_dateorders",
        df["shipping_date_dateorders"]
        < df["order_date_dateorders"],
        "shipping date >= order date",
    ))

    # 9. Delivery status must be recognized.
    results.append(_evaluate_rule(
        df,
        "delivery_status_valid",
        "delivery_status",
        ~df["delivery_status"].isin([
            "Late delivery",
            "Advance shipping",
            "Shipping on time",
            "Shipping canceled",
        ]),
        "a recognized delivery status",
    ))

    # 10. Shipping mode must be recognized.
    results.append(_evaluate_rule(
        df,
        "shipping_mode_valid",
        "shipping_mode",
        ~df["shipping_mode"].isin([
            "Standard Class",
            "Second Class",
            "First Class",
            "Same Day",
        ]),
        "a recognized shipping mode",
    ))

    # 11. Order status must be recognized.
    results.append(_evaluate_rule(
        df,
        "order_status_valid",
        "order_status",
        ~df["order_status"].isin([
            "COMPLETE",
            "PENDING_PAYMENT",
            "PROCESSING",
            "PENDING",
            "CLOSED",
            "ON_HOLD",
            "SUSPECTED_FRAUD",
            "CANCELED",
            "PAYMENT_REVIEW",
        ]),
        "a recognized order status",
    ))

    return QualityReport(
        row_count=len(df),
        results=results,
    )
