
import pandas as pd
import pytest

from src.quality.business_rules import validate_business_rules


@pytest.fixture
def valid_dataframe():
    return pd.DataFrame({
        "order_item_quantity": [1, 2],
        "order_item_product_price": [100.0, 200.0],
        "order_item_total": [90.0, 180.0],
        "days_for_shipping_real": [2, 3],
        "days_for_shipment_scheduled": [3, 4],
        "late_delivery_risk": [0, 1],
        "order_date_dateorders": pd.to_datetime([
            "2017-01-01",
            "2017-01-02",
        ]),
        "shipping_date_dateorders": pd.to_datetime([
            "2017-01-03",
            "2017-01-05",
        ]),
        "delivery_status": [
            "Advance shipping",
            "Late delivery",
        ],
        "shipping_mode": [
            "Standard Class",
            "First Class",
        ],
        "order_status": [
            "COMPLETE",
            "PROCESSING",
        ],
    })


def test_valid_dataframe_passes_all_rules(valid_dataframe):
    report = validate_business_rules(valid_dataframe)

    assert report.is_valid is True
    assert report.row_count == 2
    assert len(report.failed_rules) == 0


def test_negative_quantity_fails(valid_dataframe):
    valid_dataframe.loc[0, "order_item_quantity"] = -1

    report = validate_business_rules(valid_dataframe)

    assert report.is_valid is False
    assert "quantity_positive" in [
        rule.rule_name for rule in report.failed_rules
    ]


def test_invalid_late_delivery_risk_fails(valid_dataframe):
    valid_dataframe.loc[0, "late_delivery_risk"] = 5

    report = validate_business_rules(valid_dataframe)

    assert report.is_valid is False


def test_shipping_date_before_order_date_fails(valid_dataframe):
    valid_dataframe.loc[0, "shipping_date_dateorders"] = pd.Timestamp(
        "2016-12-30"
    )

    report = validate_business_rules(valid_dataframe)

    assert report.is_valid is False


def test_null_required_field_fails(valid_dataframe):
    valid_dataframe.loc[0, "order_item_quantity"] = None

    report = validate_business_rules(valid_dataframe)

    assert report.is_valid is False
    assert "required_fields_not_null" in [
        rule.rule_name for rule in report.failed_rules
    ]


def test_missing_column_raises_error(valid_dataframe):
    valid_dataframe.drop(
        columns=["order_item_quantity"],
        inplace=True,
    )

    with pytest.raises(ValueError, match="Missing required columns"):
        validate_business_rules(valid_dataframe)


def test_empty_dataframe_raises_error():
    with pytest.raises(ValueError, match="empty DataFrame"):
        validate_business_rules(pd.DataFrame())
