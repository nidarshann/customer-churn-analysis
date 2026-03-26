"""
Power BI Ready CSV Export Script — Customer Churn
===================================================
Generates 5 pre-aggregated CSV files ready for direct Power BI import.

Run:
    python powerbi_export.py

Output files (saved to ../5_powerbi/exports/):
    1. churn_main.csv              — cleaned customer-level data
    2. churn_by_contract.csv       — churn summary by contract type
    3. churn_by_segment.csv        — churn by internet & payment
    4. churn_kpi_summary.csv       — 14 headline KPIs
    5. churn_risk_factors.csv      — churn rates by risk factor
"""

import pandas as pd
import numpy as np
import os

DATA_PATH  = '../1_data/Telco_Customer_Churn_Raw.csv'
OUTPUT_DIR = '../5_powerbi/exports'
os.makedirs(OUTPUT_DIR, exist_ok=True)

print("Loading dataset...")
df = pd.read_csv(DATA_PATH)

# ── Feature Engineering ──────────────────────────────────────
df['ChurnBinary'] = (df['Churn'] == 'Yes').astype(int)

df['TenureBand'] = pd.cut(df['Tenure'],
    bins=[0, 12, 24, 48, 72],
    labels=['0-12 mo', '13-24 mo', '25-48 mo', '49-72 mo'])

df['ChargesBand'] = pd.cut(df['MonthlyCharges'],
    bins=[0, 35, 65, 85, 120],
    labels=['<$35', '$35-65', '$65-85', '>$85'])

df['SeniorLabel'] = df['SeniorCitizen'].map({0: 'Not Senior', 1: 'Senior Citizen'})

df['RiskScore'] = (
    (df['Contract'] == 'Month-to-month').astype(int) +
    (df['InternetService'] == 'Fiber optic').astype(int) +
    (df['Tenure'] < 12).astype(int) +
    (df['PaymentMethod'] == 'Electronic check').astype(int) +
    (df['OnlineSecurity'] == 'No').astype(int) +
    (df['TechSupport'] == 'No').astype(int)
)

df['RiskCategory'] = pd.cut(df['RiskScore'],
    bins=[-1, 1, 3, 6],
    labels=['Low Risk', 'Medium Risk', 'High Risk'])

avg_rate = df['ChurnBinary'].mean()

# ── FILE 1: Main Customer Table ──────────────────────────────
dc = df.copy()
dc['TenureBand']    = dc['TenureBand'].astype(str)
dc['ChargesBand']   = dc['ChargesBand'].astype(str)
dc['RiskCategory']  = dc['RiskCategory'].astype(str)
dc['SeniorLabel']   = dc['SeniorLabel'].astype(str)

dc.to_csv(f'{OUTPUT_DIR}/churn_main.csv', index=False)
print(f"✓ churn_main.csv — {len(dc)} rows, {len(dc.columns)} columns")

# ── FILE 2: Churn by Contract Type ───────────────────────────
contract_summary = df.groupby('Contract').agg(
    TotalCustomers   = ('ChurnBinary', 'count'),
    TotalChurned     = ('ChurnBinary', 'sum'),
    ChurnRate        = ('ChurnBinary', 'mean'),
    AvgMonthlyCharges= ('MonthlyCharges', 'mean'),
    AvgTenure        = ('Tenure', 'mean'),
    AvgTotalCharges  = ('TotalCharges', 'mean')
).reset_index()
contract_summary['RetainedCustomers'] = contract_summary['TotalCustomers'] - contract_summary['TotalChurned']
contract_summary['ChurnRate']         = contract_summary['ChurnRate'].round(4)
contract_summary['AvgMonthlyCharges'] = contract_summary['AvgMonthlyCharges'].round(2)
contract_summary['AvgTenure']         = contract_summary['AvgTenure'].round(1)
contract_summary['AvgTotalCharges']   = contract_summary['AvgTotalCharges'].round(2)
contract_summary = contract_summary.sort_values('ChurnRate', ascending=False)

contract_summary.to_csv(f'{OUTPUT_DIR}/churn_by_contract.csv', index=False)
print(f"✓ churn_by_contract.csv — {len(contract_summary)} rows")

# ── FILE 3: Churn by Segment (Internet + Payment) ────────────
segment_summary = df.groupby(['InternetService', 'PaymentMethod']).agg(
    TotalCustomers    = ('ChurnBinary', 'count'),
    TotalChurned      = ('ChurnBinary', 'sum'),
    ChurnRate         = ('ChurnBinary', 'mean'),
    AvgMonthlyCharges = ('MonthlyCharges', 'mean'),
    AvgTenure         = ('Tenure', 'mean')
).reset_index()
segment_summary['RetainedCustomers'] = segment_summary['TotalCustomers'] - segment_summary['TotalChurned']
segment_summary['ChurnRate']         = segment_summary['ChurnRate'].round(4)
segment_summary['AvgMonthlyCharges'] = segment_summary['AvgMonthlyCharges'].round(2)
segment_summary['AvgTenure']         = segment_summary['AvgTenure'].round(1)
segment_summary = segment_summary.sort_values('ChurnRate', ascending=False)

segment_summary.to_csv(f'{OUTPUT_DIR}/churn_by_segment.csv', index=False)
print(f"✓ churn_by_segment.csv — {len(segment_summary)} rows")

# ── FILE 4: KPI Summary ──────────────────────────────────────
churn_yes = df[df['Churn']=='Yes']; churn_no = df[df['Churn']=='No']

kpi_data = {
    'KPI': [
        'Total Customers', 'Total Churned', 'Retained Customers',
        'Overall Churn Rate (%)', 'Avg Monthly Charges ($)', 'Avg Tenure (months)',
        'Month-to-Month Churn Rate (%)', 'Two-Year Contract Churn Rate (%)',
        'Fiber Optic Churn Rate (%)', 'Electronic Check Churn Rate (%)',
        'Senior Citizen Churn Rate (%)', 'High Risk Customers',
        'Avg Charges Churned ($)', 'Avg Charges Retained ($)'
    ],
    'Value': [
        len(df),
        int(df['ChurnBinary'].sum()),
        int((df['Churn']=='No').sum()),
        round(avg_rate * 100, 2),
        round(df['MonthlyCharges'].mean(), 2),
        round(df['Tenure'].mean(), 1),
        round(df[df['Contract']=='Month-to-month']['ChurnBinary'].mean()*100, 2),
        round(df[df['Contract']=='Two year']['ChurnBinary'].mean()*100, 2),
        round(df[df['InternetService']=='Fiber optic']['ChurnBinary'].mean()*100, 2),
        round(df[df['PaymentMethod']=='Electronic check']['ChurnBinary'].mean()*100, 2),
        round(df[df['SeniorCitizen']==1]['ChurnBinary'].mean()*100, 2),
        int((df['RiskScore'] >= 4).sum()),
        round(churn_yes['MonthlyCharges'].mean(), 2),
        round(churn_no['MonthlyCharges'].mean(), 2),
    ],
    'Category': [
        'Headcount','Headcount','Headcount',
        'Churn','Billing','Tenure',
        'Contract','Contract',
        'Internet','Payment',
        'Demographics','Risk',
        'Billing','Billing'
    ]
}

kpi_df = pd.DataFrame(kpi_data)
kpi_df.to_csv(f'{OUTPUT_DIR}/churn_kpi_summary.csv', index=False)
print(f"✓ churn_kpi_summary.csv — {len(kpi_df)} KPIs")

# ── FILE 5: Risk Factors Summary ─────────────────────────────
risk_factors = [
    ('Month-to-month contract',  df[df['Contract']=='Month-to-month']['ChurnBinary'].mean(),          int((df['Contract']=='Month-to-month').sum()),          'Contract'),
    ('Fiber optic internet',     df[df['InternetService']=='Fiber optic']['ChurnBinary'].mean(),       int((df['InternetService']=='Fiber optic').sum()),      'Internet'),
    ('Tenure < 12 months',       df[df['Tenure']<12]['ChurnBinary'].mean(),                           int((df['Tenure']<12).sum()),                           'Tenure'),
    ('Electronic check pay',     df[df['PaymentMethod']=='Electronic check']['ChurnBinary'].mean(),    int((df['PaymentMethod']=='Electronic check').sum()),   'Payment'),
    ('Senior Citizen',           df[df['SeniorCitizen']==1]['ChurnBinary'].mean(),                    int((df['SeniorCitizen']==1).sum()),                    'Demographics'),
    ('No Online Security',       df[df['OnlineSecurity']=='No']['ChurnBinary'].mean(),                int((df['OnlineSecurity']=='No').sum()),                'Services'),
    ('No Tech Support',          df[df['TechSupport']=='No']['ChurnBinary'].mean(),                   int((df['TechSupport']=='No').sum()),                   'Services'),
    ('No Partner',               df[df['Partner']=='No']['ChurnBinary'].mean(),                       int((df['Partner']=='No').sum()),                      'Demographics'),
    ('Paperless Billing',        df[df['PaperlessBilling']=='Yes']['ChurnBinary'].mean(),              int((df['PaperlessBilling']=='Yes').sum()),             'Billing'),
    ('Monthly Charges > $65',    df[df['MonthlyCharges']>65]['ChurnBinary'].mean(),                   int((df['MonthlyCharges']>65).sum()),                  'Billing'),
]

risk_df = pd.DataFrame(risk_factors, columns=['RiskFactor','ChurnRate','AffectedCount','Category'])
risk_df['ChurnRate']         = risk_df['ChurnRate'].round(4)
risk_df['OverallChurnRate']  = round(avg_rate, 4)
risk_df['RateVsAvg']         = (risk_df['ChurnRate'] - avg_rate).round(4)
risk_df['RiskLevel']         = risk_df['ChurnRate'].apply(
    lambda x: 'High' if x > avg_rate*1.3 else ('Medium' if x > avg_rate else 'Low'))
risk_df = risk_df.sort_values('ChurnRate', ascending=False)

risk_df.to_csv(f'{OUTPUT_DIR}/churn_risk_factors.csv', index=False)
print(f"✓ churn_risk_factors.csv — {len(risk_df)} risk factors")

print(f"""
╔══════════════════════════════════════════════════════════╗
║      Power BI Export Complete — 5 Files Ready           ║
╠══════════════════════════════════════════════════════════╣
║  📁 Output folder : {OUTPUT_DIR:<38}║
║                                                          ║
║  Files generated:                                        ║
║    1. churn_main.csv           Customer-level data       ║
║    2. churn_by_contract.csv    Contract summary          ║
║    3. churn_by_segment.csv     Internet × Payment        ║
║    4. churn_kpi_summary.csv    14 headline KPIs          ║
║    5. churn_risk_factors.csv   10 risk factor rates      ║
║                                                          ║
║  In Power BI:                                            ║
║    Get Data → Text/CSV → import each file                ║
║    Create relationships on CustomerID & Contract         ║
╚══════════════════════════════════════════════════════════╝
""")
