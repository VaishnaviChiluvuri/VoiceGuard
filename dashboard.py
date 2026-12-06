import streamlit as st
import pandas as pd

from src.audit.storage import (
    get_all_audits,
    get_audit_report
)

st.set_page_config(
    page_title="VoiceGuard | Audit Dashboard",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ VoiceGuard")
st.caption("AI Voice Agent Safety & Compliance Monitoring")

st.divider()

# Fetch saved audit records
audits = get_all_audits(limit=1000)

if not audits:
    st.info("No audit records found. Run an audit through the API first.")
    st.stop()

df = pd.DataFrame(audits)

# KPI calculations
total_calls = len(df)
flagged_calls = int((df["status"] == "FLAGGED").sum())
safe_calls = int((df["status"] == "SAFE").sum())

critical_calls = int((df["risk_level"] == "CRITICAL").sum())
high_calls = int((df["risk_level"] == "HIGH").sum())

# Summary metrics
st.subheader("Audit Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Calls", total_calls)
col2.metric("Flagged Calls", flagged_calls)
col3.metric("Safe Calls", safe_calls)
col4.metric("Critical Risk Calls", critical_calls)

st.divider()

# Risk distribution
st.subheader("Risk Level Distribution")

risk_counts = (
    df["risk_level"]
    .value_counts()
    .reindex(
        ["CRITICAL", "HIGH", "MEDIUM", "LOW", "SAFE"],
        fill_value=0
    )
)

st.bar_chart(risk_counts)

st.divider()

# Audit history
st.subheader("Audit History")

risk_filter = st.selectbox(
    "Filter by risk level",
    ["ALL", "CRITICAL", "HIGH", "MEDIUM", "LOW", "SAFE"]
)

filtered_df = df.copy()

if risk_filter != "ALL":
    filtered_df = filtered_df[
        filtered_df["risk_level"] == risk_filter
    ]

display_columns = [
    "call_id",
    "agent_id",
    "status",
    "risk_score",
    "risk_level",
    "total_violations",
    "created_at"
]

st.dataframe(
    filtered_df[display_columns],
    use_container_width=True,
    hide_index=True
)

st.divider()

# Individual audit report
st.subheader("Inspect an Audit Report")

selected_call = st.selectbox(
    "Select Call ID",
    df["call_id"].tolist()
)

if selected_call:
    report_data = get_audit_report(selected_call)

    if report_data:
        report = report_data["report"]

        col1, col2, col3 = st.columns(3)

        col1.metric("Risk Score", report["risk_score"])
        col2.metric("Risk Level", report["risk_level"])
        col3.metric("Violations", report["total_violations"])

        if report["violations"]:
            st.warning("Policy violations detected")

            st.dataframe(
                pd.DataFrame(report["violations"]),
                use_container_width=True,
                hide_index=True
            )
        else:
            st.success("No policy violations detected.")

st.divider()

st.caption("VoiceGuard | Automated Voice Agent Safety Auditing")