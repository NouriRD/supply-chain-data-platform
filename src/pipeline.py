
from pathlib import Path

import pandas as pd

from src.config import SUPPLY_CHAIN_FILE
from src.ingestion.csv_reader import read_csv
from src.quality.validation import (
    ValidationResult,
    validate_orders_dataframe,
)
from src.transformations.orders import transform_orders_dataframe
from src.utils.logger import get_logger


logger = get_logger("supply_chain.pipeline")


class DataValidationError(ValueError):
    """Raised when the source dataset fails data validation."""

    def __init__(self, result: ValidationResult):
        self.result = result

        message = "Data validation failed: " + "; ".join(
            result.errors
        )

        super().__init__(message)


def run_pipeline(
    file_path: Path = SUPPLY_CHAIN_FILE,
) -> pd.DataFrame:
    """
    Execute the local supply chain pipeline.

    Steps:
        1. Read the source CSV.
        2. Validate raw data.
        3. Transform and clean the data.
        4. Return the clean DataFrame.

    No data is written or modified.
    """

    logger.info("Starting supply chain pipeline")

    try:
        # Step 1: Ingestion
        raw_df = read_csv(file_path)

        # Step 2: Raw data validation
        validation_result = validate_orders_dataframe(raw_df)

        if not validation_result.is_valid:
            logger.error(
                "Pipeline stopped: raw data validation failed"
            )
            raise DataValidationError(validation_result)

        # Step 3: Transformation
        clean_df = transform_orders_dataframe(raw_df)

        # Step 4: Pipeline completion
        logger.info(
            "Pipeline completed successfully | "
            "Raw rows: %s | Raw columns: %s | "
            "Clean rows: %s | Clean columns: %s",
            len(raw_df),
            len(raw_df.columns),
            len(clean_df),
            len(clean_df.columns),
        )

        return clean_df

    except DataValidationError:
        raise

    except Exception:
        logger.exception("Pipeline execution failed")
        raise
