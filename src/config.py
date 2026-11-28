
from pathlib import Path

# ============================================================
# PROJECT ROOT
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

# ============================================================
# PROJECT DIRECTORIES
# ============================================================

DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

SRC_DIR = PROJECT_ROOT / "src"
TESTS_DIR = PROJECT_ROOT / "tests"
NOTEBOOKS_DIR = PROJECT_ROOT / "notebooks"
RESOURCES_DIR = PROJECT_ROOT / "resources"
LOGS_DIR = PROJECT_ROOT / "logs"

# ============================================================
# SOURCE DATASETS
# ============================================================

SUPPLY_CHAIN_FILE = RAW_DATA_DIR / "DataCoSupplyChainDataset.csv"
DATA_DESCRIPTION_FILE = RAW_DATA_DIR / "DescriptionDataCoSupplyChain.csv"
ACCESS_LOGS_FILE = RAW_DATA_DIR / "tokenized_access_logs.csv"
