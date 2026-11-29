import streamlit as st
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
st.set_page_config(page_title="AquaMatch AI", page_icon="💧", layout="wide")
st.title("AquaMatch AI")
st.caption("AI-assisted industrial wastewater screening and treated-water reuse decision support — pilot")
st.warning("The local records shown are drain/lake-inlet environmental samples, NOT factory effluent. This prototype does not certify compliance, treatment suitability or reuse safety.")
samples = pd.read_csv(DATA / "local_environmental_samples.csv")
industries = pd.read_csv(DATA / "industry_leads.csv")
facilities = pd.read_csv(DATA / "cetp_capacity_references.csv")
a,b,c,d = st.columns(4)
a.metric("Environmental samples", len(samples))
b.metric("Industry leads", len(industries))
c.metric("CETP references", len(facilities))
d.metric("Factory effluent records", 0)
st.subheader("Local environmental sample profile")
area = st.selectbox("Area", ["All"] + sorted(samples["Area"].unique().tolist()))
view = samples if area=="All" else samples[samples["Area"]==area]
st.dataframe(view, use_container_width=True)
col1,col2 = st.columns(2)
with col1:
    st.bar_chart(view.set_index("Sample_ID")["BOD_mg_L"], y_label="BOD (mg/L)")
with col2:
    st.bar_chart(view.set_index("Sample_ID")["COD_mg_L"], y_label="COD (mg/L)")
st.subheader("Treatment-facility references")
st.dataframe(facilities, use_container_width=True)
st.caption("Capacity figures are survey-period references. Current status, spare capacity, accepted wastewater categories and inlet limits require direct verification.")
st.subheader("Industry leads")
st.dataframe(industries, use_container_width=True)
st.subheader("Decision-support logic")
st.markdown("""
1. Capture a dated, factory-specific laboratory report and flow.
2. Check completeness, units, sampling point and source.
3. Compare values only with documented facility acceptance limits.
4. Flag missing facility capacity, technology and pretreatment details.
5. Compare treated-water results with a buyer's written quality specification.
6. Require a qualified technical review before any operational decision.
""")
st.error("No confirmed treatment match is generated from the current dataset because factory effluent, facility acceptance limits, paired treatment results and buyer specifications are unavailable.")
