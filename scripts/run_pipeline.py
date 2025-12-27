import subprocess
import sys
from pathlib import Path
from logger_config import logger

BASE_DIR = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = BASE_DIR / "scripts"

pipeline_steps = [
    "read_raw_data.py",
    "validate_clean_data.py",
    "amazon_sales_analysis.py",
    "data_quality_report.py"
]

logger.info("Pipeline started")

for step in pipeline_steps:
    script = SCRIPTS_DIR / step
    logger.info(f"Running {step}")

    result = subprocess.run(
        [sys.executable, str(script)],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        logger.error(f"Pipeline failed at {step}")
        logger.error(result.stderr)
        sys.exit(1)

    logger.info(f"{step} completed successfully")

logger.info("Pipeline finished successfully")
