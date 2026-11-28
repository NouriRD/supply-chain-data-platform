
from src.config import (
    PROJECT_ROOT,
    DATA_DIR,
    RAW_DATA_DIR,
    PROCESSED_DATA_DIR,
    SRC_DIR,
    TESTS_DIR,
    NOTEBOOKS_DIR,
    RESOURCES_DIR,
    LOGS_DIR,
    SUPPLY_CHAIN_FILE,
    DATA_DESCRIPTION_FILE,
    ACCESS_LOGS_FILE,
)


def test_project_root_exists():
    assert PROJECT_ROOT.exists()


def test_project_directories_are_configured():
    assert DATA_DIR == PROJECT_ROOT / "data"
    assert RAW_DATA_DIR == DATA_DIR / "raw"
    assert PROCESSED_DATA_DIR == DATA_DIR / "processed"

    assert SRC_DIR == PROJECT_ROOT / "src"
    assert TESTS_DIR == PROJECT_ROOT / "tests"
    assert NOTEBOOKS_DIR == PROJECT_ROOT / "notebooks"
    assert RESOURCES_DIR == PROJECT_ROOT / "resources"
    assert LOGS_DIR == PROJECT_ROOT / "logs"


def test_source_files_are_configured():
    assert SUPPLY_CHAIN_FILE == RAW_DATA_DIR / "DataCoSupplyChainDataset.csv"
    assert DATA_DESCRIPTION_FILE == RAW_DATA_DIR / "DescriptionDataCoSupplyChain.csv"
    assert ACCESS_LOGS_FILE == RAW_DATA_DIR / "tokenized_access_logs.csv"


def test_source_file_paths_are_configured():
    assert SUPPLY_CHAIN_FILE.name == "DataCoSupplyChainDataset.csv"
    assert DATA_DESCRIPTION_FILE.name == "DescriptionDataCoSupplyChain.csv"
    assert ACCESS_LOGS_FILE.name == "tokenized_access_logs.csv"