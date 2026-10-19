from src.config import (
    PROJECT_ROOT,
    SUPPLY_CHAIN_FILE,
    DATA_DESCRIPTION_FILE,
)

print("Project root:", PROJECT_ROOT)
print("Supply chain file exists:", SUPPLY_CHAIN_FILE.exists())
print("Description file exists:", DATA_DESCRIPTION_FILE.exists())