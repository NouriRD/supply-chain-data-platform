
from src.transformations.orders import transform_orders_dataframe

import pytest


from src.pipeline import (
    DataValidationError,
    run_pipeline,
)


def create_valid_csv(file_path):
    file_path.write_text(
        "Order Id,Order Item Id,Order Customer Id,"
        "order date (DateOrders),shipping date (DateOrders),"
        "Order Item Quantity,Order Item Total\n"
        "1001,5001,2001,2017-01-01,2017-01-03,2,150.0\n",
        encoding="utf-8",
    )

    return file_path


def test_pipeline_success(tmp_path):
    file_path = create_valid_csv(
        tmp_path / "valid_orders.csv"
    )

    df = run_pipeline(file_path)

    assert len(df) == 1
    assert "order_id" in df.columns
    assert "order_item_id" in df.columns
    assert "Order Id" not in df.columns
    assert "Order Item Id" not in df.columns


def test_pipeline_validation_failure(tmp_path):
    file_path = tmp_path / "invalid_orders.csv"

    file_path.write_text(
        "Order Id,Order Item Id\n"
        "1001,5001\n",
        encoding="utf-8",
    )

    with pytest.raises(DataValidationError) as exc_info:
        run_pipeline(file_path)

    assert not exc_info.value.result.is_valid
    assert len(exc_info.value.result.errors) > 0


def test_pipeline_file_not_found(tmp_path):
    file_path = tmp_path / "missing.csv"

    with pytest.raises(FileNotFoundError):
        run_pipeline(file_path)


def test_pipeline_returns_transformed_dataframe(tmp_path):
    file_path = create_valid_csv(
        tmp_path / "valid_orders.csv"
    )

    df = run_pipeline(file_path)

    assert "order_id" in df.columns
    assert "order_item_id" in df.columns
    assert "Order Id" not in df.columns
    assert "customer_email" not in df.columns