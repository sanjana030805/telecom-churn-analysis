-- 05 - Revenue at Risk
USE telecom_churn;
SELECT Churn, COUNT(*) AS customers, ROUND(SUM(MonthlyCharges),2) AS monthly_revenue,
       ROUND(SUM(MonthlyCharges)*12,2) AS yearly_revenue_at_risk
FROM customers GROUP BY Churn;
-- Revenue by Risk Segment
SELECT Risk_Segment, ROUND(SUM(MonthlyCharges)*12,2) AS yearly_revenue
FROM customers GROUP BY Risk_Segment ORDER BY yearly_revenue DESC;
