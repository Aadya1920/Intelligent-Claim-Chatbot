import streamlit as st

st.set_page_config(
    page_title="Adjuster Dashboard",
    page_icon="📝",
    layout="wide"
)
st.markdown("""
<style>

.stApp{
    background:#FFF4F7;
}

[data-testid="stMetric"]{
    background:white;
    padding:15px;
    border-radius:15px;
    box-shadow:0px 4px 10px rgba(0,0,0,0.06);
}

</style>
""", unsafe_allow_html=True)
if st.session_state.get("role") != "Claim Adjuster":
    st.warning("Please login first")
    st.stop()
st.markdown("""
<h1 style="
color:#D946EF;
font-weight:700;
">
📝 Claim Adjuster Dashboard
</h1>
""", unsafe_allow_html=True)
#st.title("📝 Claim Adjuster Dashboard")
st.info("📝 Logged in as: Claim Adjuster")
if st.button("🚪 Logout"):
    st.session_state.clear()
    st.rerun()

st.markdown("### Welcome, Claim Adjuster")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Pending Claims", "20")

with col2:
    st.metric("Approved Claims", "85")

with col3:
    st.metric("Rejected Claims", "10")

with col4:
    st.metric("Under Review", "15")

st.markdown("---")
st.markdown("---")

st.subheader("🚨 Claim Priority Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.error("🔴 High Priority Claims\n\n5")

with col2:
    st.warning("🟡 Medium Priority Claims\n\n12")

with col3:
    st.success("🟢 Low Priority Claims\n\n18")

st.subheader("📋 Recent Claims")
import pandas as pd
import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="insurance_db",
    user="postgres",
    password="cfg1234"
)

query = """
SELECT
claim_id,
customer_name,
claim_type,
status
FROM claims
ORDER BY claim_id DESC
"""

df = pd.read_sql(query, conn)


st.dataframe(df, use_container_width=True)


st.markdown("---")
st.markdown("---")
st.subheader("📄 Claim Details")

query = """
SELECT *
FROM claims
ORDER BY claim_id DESC
"""

df = pd.read_sql(query, conn)
claim_ids = df["claim_id"].tolist()

selected_claim = st.selectbox(
    "Select Claim ID",
    claim_ids
)
selected_row = df[
    df["claim_id"] == selected_claim
].iloc[0]
st.info(f"""
Claim ID: {selected_row['claim_id']}

Customer: {selected_row['customer_name']}

Email: {selected_row['email']}

Policy Number: {selected_row['policy_number']}

Claim Type: {selected_row['claim_type']}

Incident Date: {selected_row['incident_date']}

Location: {selected_row['location']}

Status: {selected_row['status']}
""")
col1, col2 = st.columns(2)

with col1:
    if st.button("✅ Approve Claim"):

        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE claims
            SET status = 'Approved'
            WHERE claim_id = %s
            """,
            (selected_claim,)
        )

        conn.commit()

        st.success("✅ Claim Approved Successfully")

with col2:
    if st.button("❌ Reject Claim"):

        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE claims
            SET status = 'Rejected'
            WHERE claim_id = %s
            """,
            (selected_claim,)
        )

        conn.commit()

        st.error("❌ Claim Rejected")




st.markdown("---")
st.markdown("---")

st.subheader("📝 Adjuster Notes")

notes = st.text_area(
    "Enter review notes",
    placeholder="Add claim review comments..."
)

if st.button("💾 Save Notes"):
    st.success("Notes saved successfully!")

st.subheader("⚡ Claim Actions")
col1, col2 = st.columns(2)

with col1:
    if st.button(
        "✅ Approve Claim",
        key=f"approve_{selected_claim}"
    ):

        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE claims
            SET status = 'Approved'
            WHERE claim_id = %s
            """,
            (selected_claim,)
        )

        conn.commit()

        st.success("✅ Claim Approved Successfully")

with col2:
    if st.button(
        "❌ Reject Claim",
        key=f"reject_{selected_claim}"
    ):

        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE claims
            SET status = 'Rejected'
            WHERE claim_id = %s
            """,
            (selected_claim,)
        )

        conn.commit()

        st.error("❌ Claim Rejected")

    

