from pathlib import Path

# -------------------------------------------------
# Base path: C:\portfolio\amazon-sales-analysis
# -------------------------------------------------
BASE_DIR = Path("C:/Portfolio/amazon-sales-analysis")

# Define folder structure
folders = [
    BASE_DIR / "data" / "raw",
    BASE_DIR / "data" / "processed",
    BASE_DIR / "scripts",
    BASE_DIR / "notebooks",
    BASE_DIR / "outputs",
]

files = [
    BASE_DIR / "README.md",
    BASE_DIR / "requirements.txt",
    BASE_DIR / ".gitignore",
    BASE_DIR / "scripts" / "amazon_sales_analysis.py",
    BASE_DIR / "notebooks" / "exploratory_analysis.ipynb",
]

# -------------------------------------------------
# Create folders
# -------------------------------------------------
for folder in folders:
    folder.mkdir(parents=True, exist_ok=True)

# -------------------------------------------------
# Create empty files if they don't exist
# -------------------------------------------------
for file in files:
    if not file.exists():
        file.touch()

print("✅ Amazon Sales Analysis project structure created successfully!")
print(f"📁 Location: {BASE_DIR}")
