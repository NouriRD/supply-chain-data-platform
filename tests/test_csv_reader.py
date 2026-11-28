
import pandas as pd
import pytest

from src.ingestion.csv_reader import read_csv


def test_read_csv_success(tmp_path):
    file_path = tmp_path / "sample.csv"
    file_path.write_text(
        "order_id,sales\n1001,250.5\n1002,300.0\n",
        encoding="utf-8",
    )

    df = read_csv(file_path)

    assert isinstance(df, pd.DataFrame)
    assert len(df) == 2
    assert list(df.columns) == ["order_id", "sales"]


def test_read_csv_file_not_found(tmp_path):
    file_path = tmp_path / "missing.csv"

    with pytest.raises(FileNotFoundError):
        read_csv(file_path)


def test_read_csv_with_custom_separator(tmp_path):
    file_path = tmp_path / "sample.txt"
    file_path.write_text(
        "order_id;sales\n1001;250.5\n",
        encoding="utf-8",
    )

    df = read_csv(file_path, sep=";")

    assert len(df) == 1
    assert list(df.columns) == ["order_id", "sales"]



def test_read_csv_with_cp1252_encoding(tmp_path):
    file_path = tmp_path / "sample_cp1252.csv"

    file_path.write_bytes(
        "city\nMálaga\n".encode("cp1252")
    )

    df = read_csv(file_path)

    assert df.loc[0, "city"] == "Málaga"
