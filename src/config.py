
from pathlib import Path

# Project root
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Data directories
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

# Notebook directory
NOTEBOOKS_DIR = PROJECT_ROOT / "notebooks"

# Source datasets
SUPPLY_CHAIN_FILE = RAW_DATA_DIR / "DataCoSupplyChainDataset.csv"
DATA_DESCRIPTION_FILE = RAW_DATA_DIR / "DescriptionDataCoSupplyChain.csv"
