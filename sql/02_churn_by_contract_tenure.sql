-- 02 - Churn by Contract & Tenure (Biggest Driver)
USE telecom_churn;
SELECT Contract, COUNT(*) AS total, SUM(Churn_Flag) AS churned,
       ROUND(AVG(Churn_Flag)*100,2) AS churn_rate_pct
FROM customers GROUP BY Contract ORDER BY churn_rate_pct DESC;
-- Tenure groups
SELECT CASE WHEN tenure<=6 THEN '0-6 mo' WHEN tenure<=12 THEN '7-12 mo'
            WHEN tenure<=24 THEN '13-24 mo' WHEN tenure<=48 THEN '25-48 mo' ELSE '49-72 mo' END AS tenure_group,
       COUNT(*) AS total, ROUND(AVG(Churn_Flag)*100,2) AS churn_rate_pct
FROM customers GROUP BY tenure_group ORDER BY tenure_group;
