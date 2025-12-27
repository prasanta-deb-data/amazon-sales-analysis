import pandas as pd
from pathlib import Path
from logger_config import logger

# -------------------------------------------------
# Paths
# -------------------------------------------------
BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
PROCESSED_DIR.mkdir(exist_ok=True)

file_path = RAW_DIR / "sales_data.xlsx"

if not file_path.exists():
    logger.error("Raw file not found")
    raise FileNotFoundError("sales_data.xlsx missing")

df = pd.read_excel(file_path)
logger.info("Raw data loaded")

# -------------------------------------------------
# Column Mapping (Flexible)
# -------------------------------------------------
column_mapping = {
    "Qty": "Quantity",
    "quantity": "Quantity",
    "Order Qty": "Quantity",
    "Ship Type": "Shipment Type",
    "Shipment": "Shipment Type",
    "ship-service-level": "Shipment Type"
}

df.rename(columns=column_mapping, inplace=True)
logger.info("Column mapping applied")

# -------------------------------------------------
# Mandatory Columns (STRICT)
# -------------------------------------------------
mandatory_columns = [
    "Order ID",
    "Category",
    "Amount",
    "Quantity",
    "Status",
    "Fulfilment"
]

missing_mandatory = [c for c in mandatory_columns if c not in df.columns]
if missing_mandatory:
    logger.error(f"Missing mandatory columns: {missing_mandatory}")
    raise ValueError(missing_mandatory)

logger.info("All mandatory columns present")

# -------------------------------------------------
# Optional Columns (SAFE DEFAULTS)
# -------------------------------------------------
if "Shipment Type" not in df.columns:
    logger.warning("Shipment Type column missing — filling with 'Unknown'")
    df["Shipment Type"] = "Unknown"

# -------------------------------------------------
# Deduplication
# -------------------------------------------------
before = df.shape[0]
df = df.drop_duplicates(subset="Order ID")
logger.info(f"Removed {before - df.shape[0]} duplicate rows")

# -------------------------------------------------
# Data Cleaning
# -------------------------------------------------
df["Category"] = df["Category"].fillna("Unknown")
df["Status"] = df["Status"].fillna("Unknown")
df["Fulfilment"] = df["Fulfilment"].fillna("Unknown")

df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce").fillna(0)
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce").fillna(0)

# -------------------------------------------------
# Business Rules
# -------------------------------------------------
invalid = df[(df["Amount"] < 0) | (df["Quantity"] < 0)].shape[0]
df = df[(df["Amount"] >= 0) & (df["Quantity"] >= 0)]
logger.info(f"Removed {invalid} invalid rows")

# -------------------------------------------------
# Save Clean Data
# -------------------------------------------------
clean_file = PROCESSED_DIR / "sales_data_clean.xlsx"
df.to_excel(clean_file, index=False)

logger.info("Clean validated data saved successfully")
