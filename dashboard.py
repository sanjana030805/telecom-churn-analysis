
import streamlit as st
import pandas as pd, numpy as np, plotly.express as px
st.set_page_config(page_title="Telecom Churn Analytics", page_icon="📱", layout="wide")
# ---- CLEAN MODERN THEME ----
st.markdown("""
<style>
.stApp{background:#F8F9FC}
.kpi{background:white;border-radius:16px;padding:18px 20px;border:1px solid #E5E7EB;box-shadow:0 2px 8px rgba(0,0,0,0.04)}
.kpi-label{font-size:13px;color:#6B7280;font-weight:600;letter-spacing:.5px;text-transform:uppercase}
.kpi-value{font-size:32px;font-weight:800;color:#111827;line-height:1.1}
.kpi-sub{font-size:13px;color:#9CA3AF;margin-top:4px}
.card{background:white;border-radius:16px;padding:20px;border:1px solid #E5E7EB;box-shadow:0 2px 8px rgba(0,0,0,0.04);margin-bottom:16px}
h1{font-size:34px!important;font-weight:800!important;color:#111827}
h2{font-size:20px!important;color:#111827}
.stTabs [data-baseweb="tab"]{font-weight:600;font-size:15px}
div[data-testid="stExpander"]{background:white;border-radius:12px}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load():
    try: df=pd.read_csv("data/telco_churn_cleaned.csv")
    except: df=pd.read_csv("data/WA_Fn-UseC_-Telco-Customer-Churn.csv")
    if "Churn_Flag" not in df.columns: df["Churn_Flag"]=(df["Churn"]=="Yes").astype(int)
    if "Risk_Segment" not in df.columns:
        df["Risk_Segment"]=df.apply(lambda r: "High Risk" if r["Contract"]=="Month-to-month" and r["tenure"]<12 else "Medium Risk" if r["Contract"]=="Month-to-month" else "Low Risk" if r["Contract"]=="One year" else "Loyal",axis=1)
    return df
df=load()

# ---- HEADER ----
cA,cB=st.columns([3,1])
with cA:
    st.title("Telecom Customer Churn Analytics")
    st.caption("Why customers leave  •  Who will leave next  •  How to retain them  •  7,043 customers")
with cB:
    st.markdown(f"<div class='kpi'><div class='kpi-label'>Overall Churn</div><div class='kpi-value' style='color:#EF4444'>{df['Churn_Flag'].mean()*100:.1f}%</div><div class='kpi-sub'>1 in 4 customers leaves</div></div>", unsafe_allow_html=True)

# ---- TOP FILTER BAR (no sidebar mess) ----
st.markdown("<div class='card'><b>🎛️ Filters</b> — change these, everything below updates</div>", unsafe_allow_html=True)
f1,f2,f3,f4=st.columns(4)
with f1: contract=st.selectbox("Contract", ["All","Month-to-month","One year","Two year"])
with f2: internet=st.selectbox("Internet", ["All","Fiber optic","DSL","No"])
with f3: payment=st.selectbox("Payment", ["All","Electronic check","Mailed check","Bank transfer (automatic)","Credit card (automatic)"])
with f4: segment=st.selectbox("Risk Segment", ["All","High Risk","Medium Risk","Low Risk","Loyal"])
f5,f6,f7=st.columns(3)
with f5: tenure_r=st.slider("Tenure (months)",0,72,(0,72))
with f6: bill_r=st.slider("Monthly Bill ($)",18,120,(18,120))
with f7:
    st.write(""); 
    if st.button("🔄 Reset Filters", use_container_width=True): st.rerun()

fdf=df.copy()
if contract!="All": fdf=fdf[fdf["Contract"]==contract]
if internet!="All": fdf=fdf[fdf["InternetService"]==internet]
if payment!="All": fdf=fdf[fdf["PaymentMethod"]==payment]
if segment!="All": fdf=fdf[fdf["Risk_Segment"]==segment]
fdf=fdf[fdf["tenure"].between(*tenure_r) & fdf["MonthlyCharges"].between(*bill_r)]

# ---- KPI ROW ----
total=len(fdf); churned=(fdf["Churn"]=="Yes").sum(); rate=fdf["Churn_Flag"].mean()*100 if len(fdf) else 0
avg_m=fdf["MonthlyCharges"].mean() if len(fdf) else 0; rev=fdf[fdf["Churn"]=="Yes"]["MonthlyCharges"].sum()*12 if len(fdf) else 0
k1,k2,k3,k4=st.columns(4)
for col,label,val,sub,color in [
    (k1,"Customers",f"{total:,}","Filtered customers","#111827"),
    (k2,"Churn Rate",f"{rate:.1f}%",f"{churned:,} churned","#EF4444"),
    (k3,"Avg Monthly Bill",f"${avg_m:.0f}",f"Avg tenure {fdf['tenure'].mean():.0f} mo" if len(fdf) else "","#111827"),
    (k4,"Revenue at Risk / Year",f"${rev:,.0f}","Lost if churned stay churned","#F59E0B"),
]:
    col.markdown(f"<div class='kpi'><div class='kpi-label'>{label}</div><div class='kpi-value' style='color:{color}'>{val}</div><div class='kpi-sub'>{sub}</div></div>", unsafe_allow_html=True)

st.info(f"Showing **{total:,}** of **{len(df):,}** customers  •  Contract: **{contract}**  •  Internet: **{internet}**  •  Segment: **{segment}**")
if len(fdf)==0: st.warning("No customers match. Click Reset Filters."); st.stop()

# ---- TABS ----
t1,t2,t3,t4=st.tabs(["📊 Overview","🔍 Why They Leave","👥 Segments & Customers","💡 What To Do"])
with t1:
    a,b=st.columns(2)
    with a:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        fig=px.pie(fdf,names="Churn",hole=0.5,color="Churn",color_discrete_map={"No":"#10B981","Yes":"#EF4444"},title="Churn Share")
        st.plotly_chart(fig,use_container_width=True); st.markdown("</div>", unsafe_allow_html=True)
    with b:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        ct=fdf.groupby("tenure")["Churn_Flag"].mean()*100
        fig=px.line(x=ct.index,y=ct.values,title="Churn Rate by Tenure",labels={"x":"Tenure (months)","y":"Churn %"}); fig.update_traces(line_color="#4F46E5",line_width=3)
        st.plotly_chart(fig,use_container_width=True); st.markdown("</div>", unsafe_allow_html=True)
    c,d=st.columns(2)
    with c:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        t=fdf.groupby("Contract")["Churn_Flag"].mean()*100
        fig=px.bar(x=t.index,y=t.values,title="Churn by Contract",labels={"x":"Contract","y":"Churn %"},color=t.values,color_continuous_scale="Blues"); st.plotly_chart(fig,use_container_width=True); st.markdown("</div>", unsafe_allow_html=True)
    with d:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        t=fdf.groupby("Risk_Segment")["Churn_Flag"].mean()*100
        fig=px.bar(x=t.index,y=t.values,title="Churn by Risk Segment",labels={"x":"Segment","y":"Churn %"},color=t.index,color_discrete_map={"High Risk":"#EF4444","Medium Risk":"#F59E0B","Low Risk":"#10B981","Loyal":"#3B82F6"}); st.plotly_chart(fig,use_container_width=True); st.markdown("</div>", unsafe_allow_html=True)

with t2:
    st.markdown("### Top reasons — highest churn first")
    def by(col):
        t=fdf.groupby(col)["Churn_Flag"].mean()*100; t=t.sort_values()
        return px.bar(x=t.values,y=t.index,orientation="h",title=f"Churn by {col}",labels={"x":"Churn %","y":col},color=t.values,color_continuous_scale="Blues")
    a,b=st.columns(2); a.plotly_chart(by("InternetService"),use_container_width=True); b.plotly_chart(by("PaymentMethod"),use_container_width=True)
    c,d=st.columns(2); c.plotly_chart(by("TechSupport"),use_container_width=True); d.plotly_chart(by("OnlineSecurity"),use_container_width=True)

with t3:
    seg=fdf.groupby("Risk_Segment").agg(Customers=("Churn","count"),Churned=("Churn_Flag","sum"),Churn_Rate=("Churn_Flag","mean"),Avg_Monthly=("MonthlyCharges","mean")).round(2); seg["Churn_Rate"]=(seg["Churn_Rate"]*100).round(1)
    st.dataframe(seg,use_container_width=True)
    st.markdown("#### Customers in current filter")
    st.dataframe(fdf[["customerID","Contract","tenure","MonthlyCharges","InternetService","PaymentMethod","Risk_Segment","Churn"]].head(100),use_container_width=True)
    st.download_button("⬇️ Download Filtered CSV", fdf.to_csv(index=False).encode(), "churn_filtered.csv","text/csv")

with t4:
    st.markdown("### 5 actions to cut churn 26% → under 15%")
    for title,desc in [
        ("1. Convert Month-to-Month → Annual","Offer 1 month free / 10% discount. This group churns 42%."),
        ("2. First-Year Onboarding","Free TechSupport + OnlineSecurity for first 3 months. Churn peaks in Year 1."),
        ("3. Fix Fiber Optic","Audit quality + bundle discount. Fiber = highest churn + highest bill."),
        ("4. Move off Electronic Check","Auto-pay discount for bank / card. Electronic Check churn = 45%."),
        ("5. Call High-Risk Customers","Use Segments table. Personal offer before they leave."),
    ]:
        with st.expander(title): st.write(desc)
    st.success("Doing #1 + #2 + #5 can drop churn by 10-12% in 6 months.")
