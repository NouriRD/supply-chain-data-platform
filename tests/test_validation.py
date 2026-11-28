
import pandas as pd

from src.quality.validation import validate_orders_dataframe


def create_valid_dataframe():
    return pd.DataFrame({
        "Order Id": [1001, 1001, 1002],
        "Order Item Id": [1, 2, 3],
        "Order Customer Id": [10, 10, 20],
        "order date (DateOrders)": ["01/01/2017", "01/01/2017", "02/01/2017"],
        "shipping date (DateOrders)": ["03/01/2017", "03/01/2017", "04/01/2017"],
        "Order Item Quantity": [2, 1, 3],
        "Order Item Total": [200.0, 100.0, 300.0],
    })


def test_valid_dataframe():
    df = create_valid_dataframe()

    result = validate_orders_dataframe(df)

    assert result.is_valid is True
    assert result.row_count == 3
    assert result.column_count == 7
    assert result.errors == []


def test_empty_dataframe():
    df = pd.DataFrame()

    result = validate_orders_dataframe(df)

    assert result.is_valid is False
    assert "Dataset is empty" in result.errors


def test_missing_required_column():
    df = create_valid_dataframe().drop(
        columns=["Order Item Total"]
    )

    result = validate_orders_dataframe(df)

    assert result.is_valid is False
    assert any(
        "Order Item Total" in error
        for error in result.errors
    )


def test_null_primary_key():
    df = create_valid_dataframe()
    df.loc[0, "Order Item Id"] = None

    result = validate_orders_dataframe(df)

    assert result.is_valid is False
    assert any(
        "null values" in error
        for error in result.errors
    )


def test_duplicate_order_item_id():
    df = create_valid_dataframe()
    df.loc[2, "Order Item Id"] = 1

    result = validate_orders_dataframe(df)

    assert result.is_valid is False
    assert any(
        "Duplicate Order Item Id" in error
        for error in result.errors
    )
