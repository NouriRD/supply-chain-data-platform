
import logging
from pathlib import Path

import pandas as pd

from src.utils.logger import get_logger


logger = get_logger("supply_chain.ingestion")

SUPPORTED_ENCODINGS = (
    "utf-8",
    "utf-8-sig",
    "cp1252",
    "latin1",
)


def read_csv(
    file_path: Path,
    encoding: str | None = None,
    **kwargs,
) -> pd.DataFrame:
    """
    Read a CSV file using an explicit or detected supported encoding.
    """

    file_path = Path(file_path)

    logger.info("Starting CSV ingestion: %s", file_path.name)

    if not file_path.is_file():
        logger.error("Source file not found: %s", file_path)
        raise FileNotFoundError(f"Source file not found: {file_path}")

    encodings = (encoding,) if encoding else SUPPORTED_ENCODINGS

    for current_encoding in encodings:
        try:
            df = pd.read_csv(
                file_path,
                encoding=current_encoding,
                **kwargs,
            )

            logger.info(
                "CSV ingestion completed | File: %s | Encoding: %s | Rows: %s | Columns: %s",
                file_path.name,
                current_encoding,
                len(df),
                len(df.columns),
            )

            return df

        except UnicodeDecodeError:
            logger.warning(
                "Encoding %s failed for file: %s",
                current_encoding,
                file_path.name,
            )

        except Exception:
            logger.exception(
                "CSV ingestion failed | File: %s",
                file_path.name,
            )
            raise

    raise UnicodeError(
        f"Unable to decode {file_path.name} using: {encodings}"
    )
