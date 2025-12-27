import pandas as pd
from pathlib import Path
from logger_config import logger

# -------------------------------------------------
# Paths
# -------------------------------------------------
BASE_DIR = Path(__file__).resolve().parents[1]
PROCESSED_DIR = BASE_DIR / "data" / "processed"
OUTPUTS_DIR = BASE_DIR / "outputs"

OUTPUTS_DIR.mkdir(exist_ok=True)

clean_file = PROCESSED_DIR / "sales_data_clean.xlsx"

if not clean_file.exists():
    logger.error("Clean data not found for data quality report")
    raise FileNotFoundError("Run validation step first")

# -------------------------------------------------
# Load Clean Data
# -------------------------------------------------
df = pd.read_excel(clean_file)
logger.info("Clean data loaded for quality report")

# -------------------------------------------------
# 1. Basic Dataset Info
# -------------------------------------------------
quality_summary = {
    "Total Rows": df.shape[0],
    "Total Columns": df.shape[1],
    "Duplicate Rows": df.duplicated().sum()
}

# -------------------------------------------------
# 2. Missing Value Percentage
# -------------------------------------------------
missing_report = (
    df.isnull()
    .mean()
    .mul(100)
    .round(2)
    .reset_index()
)
missing_report.columns = ["Column", "Missing_Percentage"]

# -------------------------------------------------
# 3. Invalid Numeric Checks
# -------------------------------------------------
invalid_amount = (df["Amount"] < 0).sum()
invalid_quantity = (df["Quantity"] < 0).sum()

numeric_issues = pd.DataFrame({
    "Metric": ["Negative Amount Rows", "Negative Quantity Rows"],
    "Count": [invalid_amount, invalid_quantity]
})

# -------------------------------------------------
# 4. Basic Statistics
# -------------------------------------------------
stats_report = df.describe(include="all").transpose()

# -------------------------------------------------
# Save Reports
# -------------------------------------------------
with pd.ExcelWriter(OUTPUTS_DIR / "data_quality_report.xlsx") as writer:
    missing_report.to_excel(writer, sheet_name="Missing_Values", index=False)
    numeric_issues.to_excel(writer, sheet_name="Numeric_Issues", index=False)
    stats_report.to_excel(writer, sheet_name="Summary_Statistics")

# -------------------------------------------------
# Save Text Summary
# -------------------------------------------------
with open(OUTPUTS_DIR / "data_quality_summary.txt", "w") as f:
    f.write("DATA QUALITY SUMMARY\n")
    f.write("====================\n")
    for k, v in quality_summary.items():
        f.write(f"{k}: {v}\n")
    f.write(f"Negative Amount Rows: {invalid_amount}\n")
    f.write(f"Negative Quantity Rows: {invalid_quantity}\n")

logger.info("Data quality report generated successfully")
