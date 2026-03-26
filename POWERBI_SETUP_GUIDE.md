# Power BI Dashboard — Setup Guide
## Customer Churn Analysis

---

## Step 1: Import Data

1. Open Power BI Desktop
2. Click **Get Data → Text/CSV**
3. Import all 5 files from `5_powerbi/exports/`:
   - `churn_main.csv` → rename to **CustomerData**
   - `churn_by_contract.csv` → rename to **ContractSummary**
   - `churn_by_segment.csv` → rename to **SegmentSummary**
   - `churn_kpi_summary.csv` → rename to **KPIs**
   - `churn_risk_factors.csv` → rename to **RiskFactors**
4. Click **Transform Data** and verify column types

---

## Step 2: Column Types to Set

In Power Query for **CustomerData**:

| Column           | Type         |
|------------------|--------------|
| CustomerID       | Text         |
| SeniorCitizen    | Whole Number |
| Tenure           | Whole Number |
| MonthlyCharges   | Decimal      |
| TotalCharges     | Decimal      |
| ChurnBinary      | Whole Number |
| RiskScore        | Whole Number |
| Churn            | Text         |
| Contract         | Text         |

Click **Close & Apply**.

---

## Step 3: DAX Measures

Create a new table `_Measures` and add:

```dax
-- Total Customers
Total Customers = COUNTROWS('CustomerData')

-- Total Churned
Total Churned = SUM('CustomerData'[ChurnBinary])

-- Churn Rate
Churn Rate = DIVIDE([Total Churned], [Total Customers], 0)

-- Churn Rate % (formatted)
Churn Rate % = FORMAT([Churn Rate], "0.0%")

-- Retained Customers
Retained Customers = [Total Customers] - [Total Churned]

-- Avg Monthly Charges
Avg Monthly Charges = AVERAGE('CustomerData'[MonthlyCharges])

-- Avg Tenure
Avg Tenure = AVERAGE('CustomerData'[Tenure])

-- Month-to-Month Churn Rate
M2M Churn Rate =
CALCULATE([Churn Rate],
    'CustomerData'[Contract] = "Month-to-month")

-- Fiber Optic Churn Rate
Fiber Churn Rate =
CALCULATE([Churn Rate],
    'CustomerData'[InternetService] = "Fiber optic")

-- Monthly Revenue at Risk (high risk retained)
Monthly Revenue at Risk =
CALCULATE(
    SUM('CustomerData'[MonthlyCharges]),
    'CustomerData'[Churn] = "No",
    'CustomerData'[RiskScore] >= 4
)

-- High Risk Customer Count
High Risk Count =
CALCULATE(
    [Total Customers],
    'CustomerData'[RiskScore] >= 4,
    'CustomerData'[Churn] = "No"
)
```

---

## Step 4: Dashboard Pages

### Page 1 — Executive Summary
| Visual Type   | Field Config                                            |
|---------------|---------------------------------------------------------|
| Card          | [Total Customers]                                       |
| Card          | [Total Churned]                                         |
| Card          | [Churn Rate %]                                          |
| Card          | [Retained Customers]                                    |
| Card          | [Avg Monthly Charges]                                   |
| Donut Chart   | Legend: Churn \| Values: ChurnBinary                    |
| Bar Chart     | Axis: Contract \| Values: [Churn Rate]                  |
| Bar Chart     | Axis: InternetService \| Values: [Churn Rate]           |
| Bar Chart     | Axis: PaymentMethod \| Values: [Churn Rate]             |

### Page 2 — Customer Demographics
| Visual Type   | Field Config                                            |
|---------------|---------------------------------------------------------|
| Bar Chart     | Axis: TenureBand \| Values: [Churn Rate]                |
| Bar Chart     | Axis: ChargesBand \| Values: [Churn Rate]               |
| Bar Chart     | Axis: SeniorStatus \| Values: [Churn Rate]              |
| Stacked Bar   | Axis: Partner \| Legend: Churn \| Values: Count         |
| Scatter Plot  | X: Tenure \| Y: MonthlyCharges \| Size: ChurnBinary     |

### Page 3 — Services & Risk Analysis
| Visual Type   | Field Config                                            |
|---------------|---------------------------------------------------------|
| Matrix        | Rows: Contract \| Cols: InternetService \| Values: [Churn Rate] |
| Bar Chart     | Axis: TechSupport \| Values: [Churn Rate]               |
| Bar Chart     | Axis: OnlineSecurity \| Values: [Churn Rate]            |
| Bar Chart     | Axis: RiskCategory \| Values: Count                     |
| Card          | [Monthly Revenue at Risk]                               |
| Card          | [High Risk Count]                                       |

### Page 4 — KPI Tracker & Filters
**Slicers:**
- Contract (buttons)
- InternetService (dropdown)
- TenureBand (buttons)
- ChargesBand (buttons)
- SeniorStatus (buttons)
- Gender (buttons)

---

## Step 5: Conditional Formatting

Apply to churn rate visuals:
- **Red** background: Churn Rate > 25%
- **Amber** background: Churn Rate 15-25%
- **Green** background: Churn Rate < 15%

---

## Step 6: Recommended Theme Colors

| Purpose       | Hex Code  |
|---------------|-----------|
| Primary navy  | #1F3864   |
| Medium blue   | #2E75B6   |
| High risk red | #C00000   |
| Medium amber  | #ED7D31   |
| Retained green| #70AD47   |
| Background    | #F8FAFE   |
