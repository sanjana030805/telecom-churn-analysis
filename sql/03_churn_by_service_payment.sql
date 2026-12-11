-- 03 - Churn by Service & Payment
USE telecom_churn;
SELECT InternetService, COUNT(*) AS total, ROUND(AVG(Churn_Flag)*100,2) AS churn_rate_pct FROM customers GROUP BY InternetService;
SELECT PaymentMethod, COUNT(*) AS total, ROUND(AVG(Churn_Flag)*100,2) AS churn_rate_pct FROM customers GROUP BY PaymentMethod ORDER BY churn_rate_pct DESC;
SELECT TechSupport, COUNT(*) AS total, ROUND(AVG(Churn_Flag)*100,2) AS churn_rate_pct FROM customers GROUP BY TechSupport;
SELECT OnlineSecurity, COUNT(*) AS total, ROUND(AVG(Churn_Flag)*100,2) AS churn_rate_pct FROM customers GROUP BY OnlineSecurity;
SELECT PaperlessBilling, COUNT(*) AS total, ROUND(AVG(Churn_Flag)*100,2) AS churn_rate_pct FROM customers GROUP BY PaperlessBilling;
