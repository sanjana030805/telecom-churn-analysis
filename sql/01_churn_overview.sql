-- 01 - Overall Churn Overview
USE telecom_churn;
SELECT COUNT(*) AS total_customers,
       SUM(Churn_Flag) AS churned,
       ROUND(AVG(Churn_Flag)*100,2) AS churn_rate_pct,
       ROUND(AVG(MonthlyCharges),2) AS avg_monthly,
       ROUND(AVG(tenure),1) AS avg_tenure
FROM customers;
-- Churn by Yes/No
SELECT Churn, COUNT(*) AS customers, ROUND(COUNT(*)*100.0/(SELECT COUNT(*) FROM customers),2) AS pct
FROM customers GROUP BY Churn;
