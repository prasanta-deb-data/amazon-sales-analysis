import pandas as pd
from pathlib import Path

# -------------------------------------------------
# Base Directory
# -------------------------------------------------
BASE_DIR = Path(__file__).resolve().parents[1]

RAW_DIR = BASE_DIR / "data" / "raw"

# -------------------------------------------------
# Find all Excel files in raw folder
# -------------------------------------------------
excel_files = list(RAW_DIR.glob("*.xlsx"))

if not excel_files:
    raise FileNotFoundError("❌ No Excel files found in data/raw folder")

print(f"📂 Found {len(excel_files)} raw file(s):")
for file in excel_files:
    print(" -", file.name)

# -------------------------------------------------
# Read each raw file
# -------------------------------------------------
dataframes = {}

for file in excel_files:
    df = pd.read_excel(file)
    dataframes[file.stem] = df

    print("\n==============================")
    print(f"📄 File: {file.name}")
    print(f"🔢 Rows: {df.shape[0]}")
    print(f"📊 Columns: {df.shape[1]}")
    print("🧾 Column Names:")
    print(list(df.columns))
    print("==============================")

print("\n✅ Raw data loaded successfully")
