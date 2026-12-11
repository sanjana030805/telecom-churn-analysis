"""
Run full project in 1 command: python run.py
Steps: fix charges -> EDA tables -> charts -> segments -> model
"""
import subprocess, sys, os
print("="*60); print("TELECOM CHURN - FULL PROJECT"); print("="*60)
steps = [
    ("1. Fixing TotalCharges...", ["python", "fix_charges.py"]),
]
for label, cmd in steps:
    print(f"\n{label}"); subprocess.run(cmd, check=True)
# Now run analysis inline
print("\n2. Running analysis + charts + model...")
import pandas as pd, numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score
os.makedirs("outputs/charts", exist_ok=True); os.makedirs("outputs/tables", exist_ok=True)
df = pd.read_csv("data/telco_churn_cleaned.csv")
print(f"\nData: {df.shape}, Churn rate: {df['Churn_Flag'].mean()*100:.2f}%")
for col in ["Contract","InternetService","PaymentMethod","TechSupport","OnlineSecurity","PaperlessBilling"]:
    t = df.groupby(col)["Churn_Flag"].agg(["count","mean"]); t["Churn_Rate_%"]=(t["mean"]*100).round(1)
    t.to_csv(f"outputs/tables/churn_by_{col}.csv"); print(f"\n{col}:\n{t.sort_values('Churn_Rate_%',ascending=False)}")
seg = df.groupby("Risk_Segment").agg(Customers=("Churn","count"),Churn_Rate=("Churn_Flag","mean"),Avg_Monthly=("MonthlyCharges","mean")).round(2)
print("\nRisk Segments:\n", seg); seg.to_csv("outputs/tables/risk_segments.csv")
df[["customerID","Contract","tenure","MonthlyCharges","InternetService","Risk_Segment","Churn"]].to_csv("outputs/churn_risk_segments.csv", index=False)
# Charts
for name, col in [("churn_by_contract","Contract"),("churn_by_internet","InternetService"),("churn_by_payment","PaymentMethod")]:
    fig, ax = plt.subplots(figsize=(7,4)); ct = pd.crosstab(df[col], df["Churn"], normalize="index")*100; ct.plot(kind="bar", ax=ax, color=["#10B981","#F59E0B"]); ax.set_title(f"Churn by {col}"); fig.tight_layout(); fig.savefig(f"outputs/charts/{name}.png", dpi=150); plt.close(fig)
fig, ax = plt.subplots(figsize=(7,4)); sns.histplot(data=df, x="tenure", hue="Churn", bins=30, ax=ax); ax.set_title("Churn by Tenure"); fig.tight_layout(); fig.savefig("outputs/charts/churn_by_tenure.png", dpi=150); plt.close(fig)
print("\nCharts saved to outputs/charts/")
# Model
X = df.drop(["customerID","Churn","Churn_Flag","Risk_Segment","Tenure_Group"], axis=1, errors="ignore"); y = df["Churn_Flag"]
X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42,stratify=y)
cat = X.select_dtypes(include="object").columns.tolist(); num=[c for c in X.columns if c not in cat]
pre = ColumnTransformer([("cat",OneHotEncoder(handle_unknown="ignore"),cat),("num",StandardScaler(),num)])
for nm, clf in [("LogisticRegression",LogisticRegression(max_iter=1000)),("RandomForest",RandomForestClassifier(n_estimators=200,random_state=42))]:
    p=Pipeline([("pre",pre),("clf",clf)]); p.fit(X_train,y_train)
    print(f"\n{nm} AUC: {roc_auc_score(y_test,p.predict_proba(X_test)[:,1]):.3f}"); print(classification_report(y_test,p.predict(X_test)))
print("\nDONE! Check outputs/ folder")
print("Next: streamlit run dashboard.py")
