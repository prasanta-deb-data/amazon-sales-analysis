📊 Amazon Sales Data Analysis (End-to-End Data Pipeline)

🔍 Project Overview

This project analyzes Amazon seller sales data to generate business insights and investor-ready reports using a structured, production-style data pipeline.

The project demonstrates real-world data analyst skills including:

Data ingestion

Data validation & cleaning

Logging & monitoring

Data quality reporting

Business analysis

Automated reporting

🎯 Business Problem

An Amazon merchant wants to understand:

High-value sales performance

Category-level revenue

Fulfilment & shipment efficiency

Clean, reliable metrics to share with investors

🧠 Key Questions Answered

How many orders have Amount > 1000?

How many orders belong to Category = "Tops" with Quantity = 3?

What is the total sales by category?

What is the average order value by category and order status?

What is the total sales by fulfilment and shipment type?

🏗️ Project Architecture

amazon-sales-analysis/
│
├── data/
│   ├── raw/            # Original Amazon export (never modified)
│   └── processed/      # Clean & analytical datasets
│
├── scripts/
│   ├── read_raw_data.py
│   ├── validate_clean_data.py
│   ├── amazon_sales_analysis.py
│   ├── data_quality_report.py
│   ├── run_pipeline.py
│   └── logger_config.py
│
├── outputs/
│   ├── summary_metrics.txt
│   ├── data_quality_report.xlsx
│   └── data_quality_summary.txt
│
├── logs/
│   └── pipeline_YYYYMMDD_HHMMSS.log
│
├── requirements.txt
├── README.md
└── .gitignore

🔄 Data Pipeline Flow

Raw Amazon Data
      ↓
Schema Validation & Cleaning
      ↓
Clean Analytical Dataset
      ↓
Business Analysis
      ↓
Investor Reports + Data Quality Audit

🧪 Data Validation & Quality Checks

Mandatory vs optional column validation

Flexible column mapping (handles Amazon schema variations)

Duplicate order removal

Missing value handling

Business rule enforcement (no negative sales/quantity)

Automated data quality report generation

📄 Outputs:

data_quality_report.xlsx

data_quality_summary.txt

📈 Analysis Outputs (Investor-Ready)

average_amount_by_category_status.xlsx

total_sales_by_fulfilment_shipment.xlsx

Summary metrics text report

These outputs are presentation-ready and suitable for stakeholders.

🛠️ Technologies Used

Python

Pandas

Excel

Logging (production-style)

Git / GitHub

▶️ How to Run the Project

1️⃣ Install Dependencies
pip install -r requirements.txt

2️⃣ Place Raw Data
data/raw/sales_data.xlsx

3️⃣ Run Entire Pipeline (One Command)
python scripts/run_pipeline.py

🧾 Logging & Monitoring

Centralized logging with timestamps

One log file per pipeline run

Logs both INFO and ERROR events

📂 Location:

logs/pipeline_YYYYMMDD_HHMMSS.log


🚀 Future Enhancements

PostgreSQL integration with SQL analytics

Power BI interactive dashboards

Automated scheduling

Data quality threshold alerts

👤 Author

Prasanta Kumar Deb
Data Analyst | Python | SQL | Power BI