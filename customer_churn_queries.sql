-- ============================================================
-- Customer Churn Analysis — SQL Queries
-- Dataset : Telco Customer Churn (7,043 customers)
-- Database: PostgreSQL / MySQL / SQLite compatible
-- Author  : [Your Name]
-- ============================================================

-- ────────────────────────────────────────────────────────────
-- STEP 1: CREATE TABLE
-- ────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS customer_churn (
    CustomerID          VARCHAR(10) PRIMARY KEY,
    Gender              VARCHAR(10),
    SeniorCitizen       INT,
    Partner             VARCHAR(5),
    Dependents          VARCHAR(5),
    Tenure              INT,
    PhoneService        VARCHAR(5),
    MultipleLines       VARCHAR(20),
    InternetService     VARCHAR(20),
    OnlineSecurity      VARCHAR(20),
    OnlineBackup        VARCHAR(20),
    DeviceProtection    VARCHAR(20),
    TechSupport         VARCHAR(20),
    StreamingTV         VARCHAR(20),
    StreamingMovies     VARCHAR(20),
    Contract            VARCHAR(20),
    PaperlessBilling    VARCHAR(5),
    PaymentMethod       VARCHAR(35),
    MonthlyCharges      DECIMAL(8,2),
    TotalCharges        DECIMAL(10,2),
    Churn               VARCHAR(5)
);

-- ────────────────────────────────────────────────────────────
-- STEP 2: DATA QUALITY CHECKS
-- ────────────────────────────────────────────────────────────

-- 2a. Total record count
SELECT COUNT(*) AS total_customers FROM customer_churn;

-- 2b. Check for NULLs
SELECT
    SUM(CASE WHEN Tenure IS NULL THEN 1 ELSE 0 END)         AS null_tenure,
    SUM(CASE WHEN MonthlyCharges IS NULL THEN 1 ELSE 0 END) AS null_charges,
    SUM(CASE WHEN Contract IS NULL THEN 1 ELSE 0 END)       AS null_contract,
    SUM(CASE WHEN Churn IS NULL THEN 1 ELSE 0 END)          AS null_churn
FROM customer_churn;

-- 2c. Distinct churn values
SELECT Churn, COUNT(*) AS count FROM customer_churn GROUP BY Churn;

-- ────────────────────────────────────────────────────────────
-- STEP 3: KPI QUERIES
-- ────────────────────────────────────────────────────────────

-- 3a. Overall churn rate
SELECT
    COUNT(*)                                                        AS total_customers,
    SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)                   AS total_churned,
    ROUND(SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*), 2) AS churn_rate_pct
FROM customer_churn;

-- 3b. Avg monthly charges — churned vs retained
SELECT
    Churn,
    ROUND(AVG(MonthlyCharges), 2)  AS avg_monthly_charges,
    ROUND(MIN(MonthlyCharges), 2)  AS min_charges,
    ROUND(MAX(MonthlyCharges), 2)  AS max_charges,
    COUNT(*)                        AS customer_count
FROM customer_churn
GROUP BY Churn
ORDER BY Churn;

-- 3c. Avg tenure — churned vs retained
SELECT
    Churn,
    ROUND(AVG(Tenure), 1)           AS avg_tenure_months,
    ROUND(AVG(TotalCharges), 2)     AS avg_total_charges,
    ROUND(AVG(MonthlyCharges), 2)   AS avg_monthly_charges
FROM customer_churn
GROUP BY Churn;

-- ────────────────────────────────────────────────────────────
-- STEP 4: CHURN BREAKDOWN QUERIES
-- ────────────────────────────────────────────────────────────

-- 4a. Churn by Contract Type
SELECT
    Contract,
    COUNT(*)                                                                   AS total,
    SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)                              AS churned,
    ROUND(SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*), 1)     AS churn_pct,
    ROUND(AVG(MonthlyCharges), 2)                                              AS avg_monthly_charges
FROM customer_churn
GROUP BY Contract
ORDER BY churn_pct DESC;

-- 4b. Churn by Internet Service
SELECT
    InternetService,
    COUNT(*)                                                                   AS total,
    SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)                              AS churned,
    ROUND(SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*), 1)     AS churn_pct
FROM customer_churn
GROUP BY InternetService
ORDER BY churn_pct DESC;

-- 4c. Churn by Payment Method
SELECT
    PaymentMethod,
    COUNT(*)                                                                   AS total,
    SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)                              AS churned,
    ROUND(SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*), 1)     AS churn_pct
FROM customer_churn
GROUP BY PaymentMethod
ORDER BY churn_pct DESC;

-- 4d. Churn by Senior Citizen
SELECT
    CASE SeniorCitizen WHEN 1 THEN 'Senior Citizen' ELSE 'Not Senior' END     AS segment,
    COUNT(*)                                                                   AS total,
    SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)                              AS churned,
    ROUND(SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*), 1)     AS churn_pct
FROM customer_churn
GROUP BY SeniorCitizen
ORDER BY churn_pct DESC;

-- 4e. Churn by Gender
SELECT
    Gender,
    COUNT(*)                                                                   AS total,
    SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)                              AS churned,
    ROUND(SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*), 1)     AS churn_pct
FROM customer_churn
GROUP BY Gender
ORDER BY churn_pct DESC;

-- 4f. Churn by Partner & Dependents
SELECT
    Partner, Dependents,
    COUNT(*)                                                                   AS total,
    SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)                              AS churned,
    ROUND(SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*), 1)     AS churn_pct
FROM customer_churn
GROUP BY Partner, Dependents
ORDER BY churn_pct DESC;

-- 4g. Churn by Tech Support & Online Security
SELECT
    TechSupport, OnlineSecurity,
    COUNT(*)                                                                   AS total,
    SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)                              AS churned,
    ROUND(SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*), 1)     AS churn_pct
FROM customer_churn
WHERE InternetService != 'No'
GROUP BY TechSupport, OnlineSecurity
ORDER BY churn_pct DESC;

-- ────────────────────────────────────────────────────────────
-- STEP 5: TENURE BAND ANALYSIS (CASE WHEN)
-- ────────────────────────────────────────────────────────────
SELECT
    CASE
        WHEN Tenure BETWEEN 1  AND 12 THEN '0-12 months'
        WHEN Tenure BETWEEN 13 AND 24 THEN '13-24 months'
        WHEN Tenure BETWEEN 25 AND 48 THEN '25-48 months'
        WHEN Tenure BETWEEN 49 AND 72 THEN '49-72 months'
    END                                                                        AS tenure_band,
    COUNT(*)                                                                   AS total,
    SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)                              AS churned,
    ROUND(SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*), 1)     AS churn_pct,
    ROUND(AVG(MonthlyCharges), 2)                                              AS avg_charges
FROM customer_churn
GROUP BY tenure_band
ORDER BY tenure_band;

-- ────────────────────────────────────────────────────────────
-- STEP 6: ADVANCED — WINDOW FUNCTIONS
-- ────────────────────────────────────────────────────────────

-- 6a. Rank contract types by churn rate
SELECT
    Contract,
    churn_pct,
    RANK() OVER (ORDER BY churn_pct DESC) AS churn_rank
FROM (
    SELECT Contract,
        ROUND(SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*), 1) AS churn_pct
    FROM customer_churn GROUP BY Contract
) sub;

-- 6b. Running cumulative churned customers by tenure month
SELECT
    Tenure,
    COUNT(*)                                                     AS customers_at_tenure,
    SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)                 AS churned_at_tenure,
    SUM(SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END))
        OVER (ORDER BY Tenure ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS cumulative_churned
FROM customer_churn
GROUP BY Tenure
ORDER BY Tenure;

-- 6c. Customers at HIGH churn risk (multi-factor flag)
SELECT
    CustomerID, Contract, InternetService, PaymentMethod,
    Tenure, MonthlyCharges, TechSupport, OnlineSecurity,
    (
        CASE WHEN Contract = 'Month-to-month' THEN 1 ELSE 0 END +
        CASE WHEN InternetService = 'Fiber optic' THEN 1 ELSE 0 END +
        CASE WHEN Tenure < 12 THEN 1 ELSE 0 END +
        CASE WHEN PaymentMethod = 'Electronic check' THEN 1 ELSE 0 END +
        CASE WHEN OnlineSecurity = 'No' THEN 1 ELSE 0 END +
        CASE WHEN TechSupport = 'No' THEN 1 ELSE 0 END
    )                                                            AS risk_score,
    CASE
        WHEN (
            CASE WHEN Contract='Month-to-month' THEN 1 ELSE 0 END +
            CASE WHEN InternetService='Fiber optic' THEN 1 ELSE 0 END +
            CASE WHEN Tenure < 12 THEN 1 ELSE 0 END +
            CASE WHEN PaymentMethod='Electronic check' THEN 1 ELSE 0 END +
            CASE WHEN OnlineSecurity='No' THEN 1 ELSE 0 END +
            CASE WHEN TechSupport='No' THEN 1 ELSE 0 END
        ) >= 4 THEN 'HIGH RISK'
        WHEN (
            CASE WHEN Contract='Month-to-month' THEN 1 ELSE 0 END +
            CASE WHEN InternetService='Fiber optic' THEN 1 ELSE 0 END +
            CASE WHEN Tenure < 12 THEN 1 ELSE 0 END +
            CASE WHEN PaymentMethod='Electronic check' THEN 1 ELSE 0 END +
            CASE WHEN OnlineSecurity='No' THEN 1 ELSE 0 END +
            CASE WHEN TechSupport='No' THEN 1 ELSE 0 END
        ) >= 2 THEN 'MEDIUM RISK'
        ELSE 'LOW RISK'
    END                                                          AS churn_risk
FROM customer_churn
WHERE Churn = 'No'
ORDER BY risk_score DESC;

-- 6d. Monthly revenue at risk (from high-risk retained customers)
SELECT
    CASE
        WHEN (
            CASE WHEN Contract='Month-to-month' THEN 1 ELSE 0 END +
            CASE WHEN InternetService='Fiber optic' THEN 1 ELSE 0 END +
            CASE WHEN Tenure < 12 THEN 1 ELSE 0 END +
            CASE WHEN PaymentMethod='Electronic check' THEN 1 ELSE 0 END +
            CASE WHEN OnlineSecurity='No' THEN 1 ELSE 0 END +
            CASE WHEN TechSupport='No' THEN 1 ELSE 0 END
        ) >= 4 THEN 'HIGH RISK'
        WHEN (
            CASE WHEN Contract='Month-to-month' THEN 1 ELSE 0 END +
            CASE WHEN InternetService='Fiber optic' THEN 1 ELSE 0 END +
            CASE WHEN Tenure < 12 THEN 1 ELSE 0 END +
            CASE WHEN PaymentMethod='Electronic check' THEN 1 ELSE 0 END +
            CASE WHEN OnlineSecurity='No' THEN 1 ELSE 0 END +
            CASE WHEN TechSupport='No' THEN 1 ELSE 0 END
        ) >= 2 THEN 'MEDIUM RISK'
        ELSE 'LOW RISK'
    END                                                          AS risk_level,
    COUNT(*)                                                     AS customer_count,
    ROUND(SUM(MonthlyCharges), 2)                                AS monthly_revenue_at_risk,
    ROUND(AVG(MonthlyCharges), 2)                                AS avg_monthly_charges
FROM customer_churn
WHERE Churn = 'No'
GROUP BY risk_level
ORDER BY monthly_revenue_at_risk DESC;

-- ────────────────────────────────────────────────────────────
-- STEP 7: CTE — Multi-segment Churn Summary
-- ────────────────────────────────────────────────────────────
WITH segment_summary AS (
    SELECT
        Contract,
        InternetService,
        PaymentMethod,
        COUNT(*)                                                 AS total,
        SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)            AS churned,
        ROUND(AVG(MonthlyCharges), 2)                            AS avg_charges,
        ROUND(AVG(Tenure), 1)                                    AS avg_tenure
    FROM customer_churn
    GROUP BY Contract, InternetService, PaymentMethod
),
ranked AS (
    SELECT *,
        ROUND(churned * 100.0 / total, 1)                       AS churn_pct,
        RANK() OVER (PARTITION BY Contract ORDER BY churned DESC) AS rank_in_contract
    FROM segment_summary
    WHERE total >= 20
)
SELECT *
FROM ranked
WHERE rank_in_contract <= 3
ORDER BY Contract, rank_in_contract;

-- ────────────────────────────────────────────────────────────
-- STEP 8: EXPORT VIEW FOR POWER BI
-- ────────────────────────────────────────────────────────────
CREATE OR REPLACE VIEW vw_churn_powerbi AS
SELECT
    CustomerID,
    Gender,
    CASE SeniorCitizen WHEN 1 THEN 'Senior' ELSE 'Non-Senior' END   AS SeniorStatus,
    Partner,
    Dependents,
    Tenure,
    CASE
        WHEN Tenure BETWEEN 1  AND 12 THEN '0-12 mo'
        WHEN Tenure BETWEEN 13 AND 24 THEN '13-24 mo'
        WHEN Tenure BETWEEN 25 AND 48 THEN '25-48 mo'
        ELSE '49-72 mo'
    END                                                              AS TenureBand,
    PhoneService,
    InternetService,
    OnlineSecurity,
    TechSupport,
    StreamingTV,
    StreamingMovies,
    Contract,
    PaperlessBilling,
    PaymentMethod,
    MonthlyCharges,
    CASE
        WHEN MonthlyCharges < 35  THEN '<$35'
        WHEN MonthlyCharges < 65  THEN '$35-65'
        WHEN MonthlyCharges < 85  THEN '$65-85'
        ELSE '>$85'
    END                                                              AS ChargesBand,
    TotalCharges,
    Churn,
    CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END                        AS ChurnBinary,
    (
        CASE WHEN Contract='Month-to-month' THEN 1 ELSE 0 END +
        CASE WHEN InternetService='Fiber optic' THEN 1 ELSE 0 END +
        CASE WHEN Tenure < 12 THEN 1 ELSE 0 END +
        CASE WHEN PaymentMethod='Electronic check' THEN 1 ELSE 0 END +
        CASE WHEN OnlineSecurity='No' THEN 1 ELSE 0 END +
        CASE WHEN TechSupport='No' THEN 1 ELSE 0 END
    )                                                                AS RiskScore
FROM customer_churn;
