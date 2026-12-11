# Power BI Dashboard Guide

## How to Build (10 mins)
1. Open Power BI Desktop -> Get Data -> Text/CSV -> select `data/telco_churn_cleaned.csv`
2. Create these measures (DAX) - copy from `DAX_Measures.txt`
3. Build 2 pages:

### Page 1 - Overview
- KPI Cards: Total Customers, Churned, Churn Rate, Avg Monthly, Revenue at Risk
- Pie: Churn Yes/No
- Bar: Churn Rate by Contract
- Line: Churn Rate by Tenure
- Slicers: Contract, InternetService, Risk_Segment, PaymentMethod

### Page 2 - Risk & Retention
- Bar: Churn by PaymentMethod, TechSupport, OnlineSecurity
- Table: High-Risk customers (customerID, Contract, tenure, MonthlyCharges)
- Matrix: Risk_Segment x Contract -> Churn Rate

## Filters to Show in Demo
- Slicer Contract = Month-to-month -> Churn jumps to ~42%
- Slicer Risk_Segment = High Risk -> Show who to call

## Export
File -> Export -> PDF for submission, or Publish to Power BI Service for link.
