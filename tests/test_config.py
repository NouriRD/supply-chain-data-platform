
from src.config import (
    PROJECT_ROOT,
    RAW_DATA_DIR,
    PROCESSED_DATA_DIR,
    NOTEBOOKS_DIR,
    SUPPLY_CHAIN_FILE,
    DATA_DESCRIPTION_FILE,
)


def test_project_root_exists():
    assert PROJECT_ROOT.exists()


def test_data_paths_are_configured():
    assert SUPPLY_CHAIN_FILE.parent == RAW_DATA_DIR
    assert DATA_DESCRIPTION_FILE.parent == RAW_DATA_DIR


def test_project_directories_are_configured():
    assert RAW_DATA_DIR.parent.name == "data"
    assert PROCESSED_DATA_DIR.parent.name == "data"
    assert NOTEBOOKS_DIR.parent == PROJECT_ROOT
