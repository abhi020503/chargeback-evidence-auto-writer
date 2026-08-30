import streamlit as st
import pandas as pd
from src.scorer import score_transactions
from src.evidence_generator import generate_evidence

st.set_page_config(
    page_title="Chargeback Evidence Auto‑Writer",
    page_icon="🛡️",
    layout="wide"
)

# Sidebar
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2920/2920323.png", width=80)
    st.title("How to Use")
    st.markdown("""
    1. Upload a CSV with transaction data  
    2. View risk scores + evidence drafts  
    3. Download scored CSV for further analysis
    
    **Columns expected:**  
    - txn_id, amount, payment_method, device_type,  
      email_age_days, is_first_purchase, time_of_day
    """)
    
    st.divider()
    st.markdown("### 📊 Current Metrics")
    st.metric("Precision", "0.84")
    st.metric("Recall", "0.85")
    st.metric("F1 Score", "0.85")
    st.metric("False Positive Rate", "6.57%")

# Main content
st.title("🛡️ Chargeback Evidence Auto‑Writer")
st.markdown("**Razorpay AI Buildathon — Track 02 (AI Risk Manager, defense‑only)**")
st.markdown("Auto‑detect high‑risk transactions and generate bank‑ready evidence drafts in seconds.")

st.divider()

# File uploader
uploaded = st.file_uploader("📁 Upload transactions CSV", type=["csv"])

if uploaded:
    df = pd.read_csv(uploaded)
    scored = score_transactions(df)
    
    # Generate evidence for all risk levels
    scored['evidence_draft'] = scored.apply(generate_evidence, axis=1)
    
    # Summary cards
    total = len(scored)
    high = len(scored[scored['risk_level'] == 'high'])
    medium = len(scored[scored['risk_level'] == 'medium'])
    low = len(scored[scored['risk_level'] == 'low'])
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Transactions", total)
    col2.metric("🔴 High Risk", high)
    col3.metric("🟡 Medium Risk", medium)
    col4.metric("🟢 Low Risk", low)
    
    st.divider()
    
    # High-risk table
    if high > 0:
        st.markdown("### 🔴 High‑Risk Transactions (Evidence Drafts Ready)")
        high_risk_df = scored[scored['risk_level'] == 'high'][['txn_id', 'amount', 'payment_method', 'evidence_draft']]
        st.dataframe(high_risk_df, use_container_width=True)
    else:
        st.markdown("### 🔴 High‑Risk Transactions")
        st.info("No high‑risk transactions in this dataset.")
    
    st.divider()
    
    # Medium-risk table
    if medium > 0:
        st.markdown("### 🟡 Medium‑Risk Transactions (Monitor Closely)")
        medium_risk_df = scored[scored['risk_level'] == 'medium'][['txn_id', 'amount', 'payment_method', 'evidence_draft']]
        st.dataframe(medium_risk_df, use_container_width=True)
    else:
        st.markdown("### 🟡 Medium‑Risk Transactions")
        st.info("No medium‑risk transactions in this dataset.")
    
    st.divider()
    
    # Low-risk table
    if low > 0:
        st.markdown("### 🟢 Low‑Risk Transactions (Standard Processing)")
        low_risk_df = scored[scored['risk_level'] == 'low'][['txn_id', 'amount', 'payment_method', 'evidence_draft']]
        st.dataframe(low_risk_df, use_container_width=True)
    else:
        st.markdown("### 🟢 Low‑Risk Transactions")
        st.info("No low‑risk transactions in this dataset.")
    
    st.divider()
    
    # Download button
    csv = scored.to_csv(index=False)
    st.download_button(
        label="📥 Download Scored CSV",
        data=csv,
        file_name="scored_transactions.csv",
        mime="text/csv",
        use_container_width=True
    )
    
    st.divider()
    st.info("💡 **Tip:** High‑risk transactions (score ≥ 6) get full evidence drafts. Medium‑risk get monitoring suggestions. Low‑risk get standard processing notes.")

else:
    st.info("👆 Upload a CSV file to get started")
    
    # Show sample
    st.markdown("### 📝 Sample Data Format")
    sample = pd.DataFrame({
        'txn_id': ['TXN0001', 'TXN0002'],
        'amount': [1500, 3500],
        'payment_method': ['UPI', 'COD'],
        'device_type': ['mobile', 'desktop'],
        'email_age_days': [30, 2],
        'is_first_purchase': [False, True],
        'time_of_day': [14, 1]
    })
    st.dataframe(sample, use_container_width=True)