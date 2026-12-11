# Telecom Customer Churn Analysis Project

## Problem
26% of telecom customers are leaving. Company is losing revenue.
Goal: Find WHY they leave, WHO will leave next, HOW to stop them.

## Dataset
- `data/WA_Fn-UseC_-Telco-Customer-Churn.csv` - Raw Kaggle data (7,043 customers, 21 columns)
- `data/telco_churn_cleaned.csv` - Cleaned data with Risk_Segment + Churn_Flag
- Target: `Churn` (Yes / No)

## Project Structure (same as E-commerce project)
```
telecom-churn-analysis/
├── data/                  Raw + cleaned CSV
├── outputs/               Charts + tables + segments CSV (created by run.py)
├── powerbi/               Power BI guide + DAX measures
├── sql/                   MySQL / SQL analysis queries
├── dashboard.py           Streamlit dashboard (main demo)
├── fix_charges.py         Fix TotalCharges (like fix_date.py)
├── mysql_connection.py    Load data into MySQL
├── run.py                 Run full project in 1 command
├── requirements.txt
├── .gitignore
└── README.md
```

## How To Run - 1 Command
```bash
pip install -r requirements.txt
python run.py
```
This will: clean data -> create outputs/charts + tables -> train model -> print summary
Then for dashboard:
```bash
streamlit run dashboard.py
```

## How To Run Step-by-Step
```bash
python fix_charges.py
python sql/01_churn_overview.sql   # in MySQL Workbench
streamlit run dashboard.py
```

## Key Findings
1. Contract: Month-to-month ~42% churn vs 2-year ~3%
2. Tenure: Highest churn in first 12 months
3. Fiber Optic: ~42% churn, highest bill
4. No TechSupport / No OnlineSecurity: ~42% vs ~15% with it
5. Electronic Check: ~45% churn
6. High Monthly Charges: Churned pay more

## Segments
| Segment | Definition | Action |
|---|---|---|
| High Risk | Month-to-month + tenure <12 | Call + retention offer |
| Medium Risk | Month-to-month | Nudge to annual |
| Low Risk | One year | Discount to 2-year |
| Loyal | Two year | Loyalty reward |

## Model
Logistic Regression + Random Forest, Accuracy ~79%, AUC ~0.84

## Recommendations
1. Annual contract discount (1 month free)
2. Free TechSupport for first 3 months for new customers
3. Fix Fiber quality + bundle discount
4. Auto-pay discount to move off Electronic Check
5. Call High-Risk customers before they leave

## Tools
Python, Pandas, Matplotlib, Seaborn, Plotly, Scikit-learn, Streamlit, SQL/MySQL, Power BI

## For Viva - 1 Minute
"I analysed 7043 telecom customers. 26% churned. Contract is biggest driver. I built 4 risk segments, a prediction model with 0.84 AUC, SQL + Power BI + Streamlit dashboard, and gave 5 recommendations to cut churn to under 15%."
