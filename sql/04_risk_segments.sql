-- 04 - Risk Segments - Who to Call First
USE telecom_churn;
SELECT Risk_Segment, COUNT(*) AS customers, SUM(Churn_Flag) AS churned,
       ROUND(AVG(Churn_Flag)*100,2) AS churn_rate_pct,
       ROUND(AVG(MonthlyCharges),2) AS avg_monthly,
       ROUND(AVG(tenure),1) AS avg_tenure
FROM customers GROUP BY Risk_Segment ORDER BY churn_rate_pct DESC;
-- High-Risk list for retention team
SELECT customerID, Contract, tenure, MonthlyCharges, InternetService, PaymentMethod, TechSupport
FROM customers WHERE Risk_Segment='High Risk' ORDER BY MonthlyCharges DESC LIMIT 50;
