import pandas as pd
from pathlib import Path
from logger_config import logger

BASE_DIR = Path(__file__).resolve().parents[1]
PROCESSED_DIR = BASE_DIR / "data" / "processed"
OUTPUTS_DIR = BASE_DIR / "outputs"
OUTPUTS_DIR.mkdir(exist_ok=True)

clean_file = PROCESSED_DIR / "sales_data_clean.xlsx"

if not clean_file.exists():
    logger.error("Clean data not found")
    raise FileNotFoundError("Run validation step first")

df = pd.read_excel(clean_file)
logger.info("Clean data loaded for analysis")

sales_above_1000 = df[df["Amount"] > 1000].shape[0]
tops_qty_3 = df[(df["Category"] == "Tops") & (df["Quantity"] == 3)].shape[0]

logger.info(f"Sales > 1000: {sales_above_1000}")
logger.info(f"Tops with quantity 3: {tops_qty_3}")

avg_category_status = df.groupby(
    ["Category", "Status"], as_index=False
)["Amount"].mean()

fulfilment_sales = df.groupby(
    ["Fulfilment", "Shipment Type"], as_index=False
)["Amount"].sum()

avg_category_status.to_excel(
    PROCESSED_DIR / "average_amount_by_category_status.xlsx",
    index=False
)

fulfilment_sales.to_excel(
    PROCESSED_DIR / "total_sales_by_fulfilment_shipment.xlsx",
    index=False
)

with open(OUTPUTS_DIR / "summary_metrics.txt", "w") as f:
    f.write(f"Sales > 1000: {sales_above_1000}\n")
    f.write(f"Tops with Qty 3: {tops_qty_3}\n")

logger.info("Analysis completed and reports exported")
