"""
Load cleaned data into MySQL - like E-commerce project
1. Create DB in MySQL Workbench: CREATE DATABASE telecom_churn;
2. Update USER / PASSWORD below
3. Run: python mysql_connection.py
Then run sql/*.sql in Workbench
"""
import pandas as pd
try:
    import mysql.connector
except ImportError:
    print("Install: pip install mysql-connector-python"); raise SystemExit

HOST="localhost"; USER="root"; PASSWORD="your_password"; DATABASE="telecom_churn"
df = pd.read_csv("data/telco_churn_cleaned.csv")
print(f"Loaded {len(df)} rows from CSV")
conn = mysql.connector.connect(host=HOST, user=USER, password=PASSWORD)
cur = conn.cursor()
cur.execute(f"CREATE DATABASE IF NOT EXISTS {DATABASE}")
cur.execute(f"USE {DATABASE}")
cur.execute("DROP TABLE IF EXISTS customers")
# Create table - keep it simple, all key columns
cur.execute("""
CREATE TABLE customers (
  customerID VARCHAR(50),
  gender VARCHAR(10), SeniorCitizen VARCHAR(10), Partner VARCHAR(10), Dependents VARCHAR(10),
  tenure INT, PhoneService VARCHAR(10), MultipleLines VARCHAR(30),
  InternetService VARCHAR(20), OnlineSecurity VARCHAR(30), OnlineBackup VARCHAR(30),
  DeviceProtection VARCHAR(30), TechSupport VARCHAR(30), StreamingTV VARCHAR(30), StreamingMovies VARCHAR(30),
  Contract VARCHAR(30), PaperlessBilling VARCHAR(10), PaymentMethod VARCHAR(50),
  MonthlyCharges DECIMAL(10,2), TotalCharges DECIMAL(10,2),
  Churn VARCHAR(10), Churn_Flag INT, Risk_Segment VARCHAR(20)
)
""")
cols = ["customerID","gender","SeniorCitizen","Partner","Dependents","tenure","PhoneService","MultipleLines","InternetService","OnlineSecurity","OnlineBackup","DeviceProtection","TechSupport","StreamingTV","StreamingMovies","Contract","PaperlessBilling","PaymentMethod","MonthlyCharges","TotalCharges","Churn","Churn_Flag","Risk_Segment"]
placeholders = ",".join(["%s"]*len(cols))
for _, row in df[cols].iterrows():
    cur.execute(f"INSERT INTO customers ({','.join(cols)}) VALUES ({placeholders})", tuple(row))
conn.commit()
print(f"Inserted {len(df)} rows into {DATABASE}.customers")
cur.close(); conn.close()
print("Done! Now open sql/ files in MySQL Workbench and run them.")
