"""
Fix TotalCharges - like fix_date.py in E-commerce project
TotalCharges is text because of blank spaces. Convert to numeric.
Run: python fix_charges.py
"""
import pandas as pd, os
os.makedirs("data", exist_ok=True)
df = pd.read_csv("data/WA_Fn-UseC_-Telco-Customer-Churn.csv")
print("Before:", df.shape)
print("TotalCharges dtype before:", df["TotalCharges"].dtype)
print("Missing / blank TotalCharges:", (df["TotalCharges"].astype(str).str.strip()=="").sum())
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
missing = df["TotalCharges"].isna().sum()
print(f"Missing after conversion: {missing} - filling as MonthlyCharges * tenure")
df["TotalCharges"] = df["TotalCharges"].fillna(df["MonthlyCharges"] * df["tenure"])
# Other cleaning
df["SeniorCitizen"] = df["SeniorCitizen"].map({0:"No", 1:"Yes"}) if df["SeniorCitizen"].dtype != object else df["SeniorCitizen"]
df["Churn_Flag"] = (df["Churn"]=="Yes").astype(int)
def risk(r):
    if r["Contract"]=="Month-to-month" and r["tenure"]<12: return "High Risk"
    elif r["Contract"]=="Month-to-month": return "Medium Risk"
    elif r["Contract"]=="One year": return "Low Risk"
    else: return "Loyal"
df["Risk_Segment"] = df.apply(risk, axis=1)
df["Tenure_Group"] = pd.cut(df["tenure"], [-1,6,12,24,48,72], labels=["0-6 mo","7-12 mo","13-24 mo","25-48 mo","49-72 mo"])
df.to_csv("data/telco_churn_cleaned.csv", index=False)
print("Saved: data/telco_churn_cleaned.csv", df.shape)
print("Churn rate:", round(df["Churn_Flag"].mean()*100,2), "%")
