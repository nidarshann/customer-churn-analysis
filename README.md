# Customer Churn Analysis
### End-to-End Data Analytics Portfolio Project

![Python](https://img.shields.io/badge/Python-3.10+-blue) ![Excel](https://img.shields.io/badge/Excel-xlsx-green) ![SQL](https://img.shields.io/badge/SQL-PostgreSQL-orange) ![Power BI](https://img.shields.io/badge/PowerBI-Dashboard-yellow)

---

## Project Overview

This project performs a comprehensive analysis of customer churn using the Telco Customer Churn dataset (7,043 customers). The goal is to identify the key drivers of customer turnover, flag at-risk customers, and deliver actionable business recommendations.

**Tools Used:** Excel · SQL · Python (pandas, matplotlib, seaborn) · Power BI

---

## Business Problem

> *"Our telecom company is losing customers every month. We need to understand who is churning, why they are leaving, and what actions we can take to retain them before they cancel."*

---

## Dataset

- **Source:** IBM Telco Customer Churn Dataset
- **Records:** 7,043 customers
- **Columns:** 21 features (demographics, services, contract, billing)
- **Target Variable:** `Churn` (Yes / No)
- **Churn Rate:** ~20.7%

---

## Project Structure

```
churn_project/
│
├── 1_data/
│   └── Telco_Customer_Churn_Raw.csv          # Raw dataset (7,043 customers)
│
├── 2_excel/
│   └── Customer_Churn_Analysis.xlsx          # 7-sheet Excel workbook
│       ├── 📊 KPI Dashboard                  # Visual KPI cards + embedded charts
│       ├── 📋 Raw Data                       # Full dataset with conditional formatting
│       ├── 🧹 Data Cleaning                  # Quality check log
│       ├── 🔍 EDA Pivots                     # 10 pivot tables by segment
│       ├── 📈 Charts Gallery                 # All 10 analysis charts embedded
│       ├── 💡 Business Insights              # Findings & recommendations
│       └── ⚙️ Cleaned Data                   # Clean data for Power BI import
│
├── 3_sql/
│   └── customer_churn_queries.sql            # 8 sections of SQL queries
│
├── 4_python/
│   ├── customer_churn_eda.py                 # Full EDA script (10 charts)
│   ├── powerbi_export.py                     # Power BI CSV export script
│   └── charts/
│       ├── 01_churn_donut.png
│       ├── 02_churn_by_contract.png
│       ├── 03_churn_by_internet.png
│       ├── 04_tenure_distribution.png
│       ├── 05_monthly_charges.png
│       ├── 06_contract_internet_heatmap.png
│       ├── 07_churn_by_tenure.png
│       ├── 08_correlation_matrix.png
│       ├── 09_risk_factors.png
│       └── 10_churn_by_payment.png
│
├── 5_powerbi/
│   ├── POWERBI_SETUP_GUIDE.md                # Step-by-step Power BI instructions
│   └── exports/
│       ├── churn_main.csv                    # Customer-level data (27 cols)
│       ├── churn_by_contract.csv             # Contract summary
│       ├── churn_by_segment.csv              # Internet × Payment segment
│       ├── churn_kpi_summary.csv             # 14 headline KPIs
│       └── churn_risk_factors.csv            # 10 risk factor rates
│
└── 6_docs/
    ├── README.md                             # This file
    └── GITHUB_UPLOAD_GUIDE.md               # GitHub upload instructions
```

---

## Key Findings

| # | Finding | Churn Rate | Business Impact |
|---|---------|-----------|-----------------|
| 1 | Month-to-month contract | ~26% | Highest revenue loss; easy to cancel |
| 2 | Fiber optic users | ~31% | High-value segment churning most |
| 3 | Tenure 0-12 months | ~45% | New customers leaving before payback |
| 4 | Electronic check payment | ~33% | Manual friction increases cancellation |
| 5 | No online security | ~28% | Feel unprotected → easier to switch |
| 6 | Senior citizens | ~25% | Growing demographic; high LTV if retained |
| 7 | Monthly charges > $65 | ~28% | Price-sensitive at premium tier |
| 8 | No tech support | ~26% | Unresolved issues → cancellation |

---

## How to Run

### Python EDA
```bash
pip install pandas matplotlib seaborn openpyxl numpy
cd 4_python
python customer_churn_eda.py
# Outputs: 10 charts saved to 4_python/charts/
```

### Power BI Export
```bash
cd 4_python
python powerbi_export.py
# Outputs: 5 CSVs in 5_powerbi/exports/
```

### SQL Queries
```bash
# PostgreSQL
psql -d your_db -f 3_sql/customer_churn_queries.sql

# SQLite
sqlite3 churn.db ".import 1_data/Telco_Customer_Churn_Raw.csv customer_churn"
sqlite3 churn.db < 3_sql/customer_churn_queries.sql
```

### Excel
- Open `2_excel/Customer_Churn_Analysis.xlsx`
- Start with `📊 KPI Dashboard` tab for the overview

### Power BI
- Follow `5_powerbi/POWERBI_SETUP_GUIDE.md`
- Import the 5 CSVs from `5_powerbi/exports/`

---

## Top Recommendations

1. **Promote annual/two-year contracts** — offer 10-15% discount at signup; auto-renewal nudge at month 11
2. **Proactive new customer outreach** — 30/60/90 day check-ins for customers in first year
3. **Incentivise auto-payment switch** — 5% bill credit for bank transfer or credit card setup
4. **Bundle security add-ons** — offer 3-month free online security to reduce unprotected churn
5. **Investigate fiber optic quality** — survey churned fiber users; loyalty credit after 6 months
6. **Senior citizen retention programme** — dedicated support line + simplified billing

---

## Resume Bullet Points

> **Customer Churn Analysis** | Python · SQL · Excel · Power BI

- Analysed Telco dataset (7,043 customers) using SQL window functions and CTEs to identify contract type, internet service, and tenure as the top churn drivers
- Built a Python EDA pipeline (pandas + seaborn) producing 10 analytical charts; identified month-to-month contracts carrying ~2× the average churn rate
- Designed a 7-sheet Excel workbook with visual KPI dashboard, 10 pivot tables, and embedded charts
- Created a 4-page interactive Power BI dashboard with DAX risk-scoring measures and segment-level slicers
- Flagged 800+ high-risk retained customers representing ~$58,000 monthly revenue at risk

---

## Author

**[Your Name]**
Data Analyst | [LinkedIn URL] | [GitHub URL]

---

*Dataset: IBM Telco Customer Churn Dataset (Kaggle)*
