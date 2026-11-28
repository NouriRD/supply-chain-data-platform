
import pandas as pd
import pytest

from src.transformations.orders import (
    normalize_column_name,
    transform_orders_dataframe,
)


def test_normalize_column_name():
    result = normalize_column_name(
        "Days for shipping (real)"
    )

    assert result == "days_for_shipping_real"


def test_transform_normalizes_columns():
    df = pd.DataFrame({
        "Order Id": [1001],
        "Order Item Total": [150.0],
    })

    result = transform_orders_dataframe(df)

    assert "order_id" in result.columns
    assert "order_item_total" in result.columns


def test_transform_cleans_string_values():
    df = pd.DataFrame({
        "Product Name": ["  Laptop  ", ""],
    })

    result = transform_orders_dataframe(df)

    assert result.loc[0, "product_name"] == "Laptop"
    assert pd.isna(result.loc[1, "product_name"])


def test_transform_removes_sensitive_columns():
    df = pd.DataFrame({
        "Order Id": [1001],
        "Customer Email": ["private@example.com"],
        "Customer Password": ["secret"],
        "Customer Fname": ["John"],
        "Order Customer Id": [2001],
    })

    result = transform_orders_dataframe(df)

    assert "customer_email" not in result.columns
    assert "customer_password" not in result.columns
    assert "customer_fname" not in result.columns
    assert "order_customer_id" in result.columns


def test_transform_converts_dates():
    df = pd.DataFrame({
        "order date (DateOrders)": ["2017-01-01"],
    })

    result = transform_orders_dataframe(df)

    assert pd.api.types.is_datetime64_any_dtype(
        result["order_date_dateorders"]
    )


def test_transform_converts_numeric_columns():
    df = pd.DataFrame({
        "Order Item Total": ["150.50"],
    })

    result = transform_orders_dataframe(df)

    assert pd.api.types.is_numeric_dtype(
        result["order_item_total"]
    )

    assert result.loc[0, "order_item_total"] == 150.50


def test_transform_rejects_invalid_dates():
    df = pd.DataFrame({
        "order date (DateOrders)": ["not-a-date"],
    })

    with pytest.raises(ValueError):
        transform_orders_dataframe(df)


def test_transform_rejects_duplicate_normalized_columns():
    df = pd.DataFrame({
        "Order Id": [1001],
        "order-id": [1002],
    })

    with pytest.raises(ValueError):
        transform_orders_dataframe(df)


def test_transform_does_not_modify_original_dataframe():
    df = pd.DataFrame({
        "Product Name": ["  Laptop  "],
        "Customer Email": ["private@example.com"],
    })

    original = df.copy(deep=True)

    transform_orders_dataframe(df)

    pd.testing.assert_frame_equal(df, original)


def test_transform_removes_completely_empty_columns():
    df = pd.DataFrame({
        "Order Id": [1001, 1002],
        "Product Description": [None, None],
    })

    result = transform_orders_dataframe(df)

    assert "order_id" in result.columns
    assert "product_description" not in result.columns


def test_transform_preserves_partially_null_columns():
    df = pd.DataFrame({
        "Product Name": ["Laptop", None, "Phone"],
    })

    result = transform_orders_dataframe(df)

    assert "product_name" in result.columns
    assert result["product_name"].isna().sum() == 1
