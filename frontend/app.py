import streamlit as st
import requests
from datetime import datetime

# ----------------------
# Configuration
# ----------------------
BACKEND_URL = "http://localhost:8000"

st.set_page_config(
    page_title="Invoice HITL Review",
    page_icon="🧾",
    layout="wide"
)

# ----------------------
# Helper functions
# ----------------------
def get_pending_invoices():
    try:
        res = requests.get(f"{BACKEND_URL}/human-review/pending")
        return res.json()
    except Exception as e:
        st.error(f"Backend not reachable: {e}")
        return []


def submit_decision(checkpoint_id, decision):
    payload = {
        "checkpoint_id": checkpoint_id,
        "decision": decision,
        "reviewer_id": "human_reviewer",
        "notes": f"{decision} via Streamlit UI"
    }
    res = requests.post(
        f"{BACKEND_URL}/human-review/decision",
        json=payload
    )
    return res.status_code == 200


# ----------------------
# UI Header
# ----------------------
st.title("🧾 Invoice Human-in-the-Loop Review")
st.caption("Review failed invoice matches and resume the workflow")

st.divider()

# ----------------------
# Load Data
# ----------------------
invoices = get_pending_invoices()

if not invoices:
    st.success("🎉 No pending invoices for review")
    st.stop()

# ----------------------
# Dashboard Table
# ----------------------
st.subheader("Pending Invoices")

for inv in invoices:
    with st.expander(f"Invoice {inv['invoice_id']}"):
        col1, col2, col3 = st.columns(3)

        col1.metric("Vendor", inv["vendor_name"])
        col2.metric("Amount", f"₹ {inv['amount']}")
        col3.metric("Status", inv["status"])

        st.markdown("**Reason for hold:**")
        st.error(inv["reason_for_hold"])

        st.caption(f"Created at: {inv['created_at']}")

        action_col1, action_col2 = st.columns(2)

        with action_col1:
            if st.button(
                "✅ Approve",
                key=f"approve_{inv['checkpoint_id']}",
                use_container_width=True
            ):
                if submit_decision(inv["checkpoint_id"], "ACCEPT"):
                    st.success("Invoice approved and workflow resumed")
                    st.rerun()

        with action_col2:
            if st.button(
                "❌ Reject",
                key=f"reject_{inv['checkpoint_id']}",
                use_container_width=True
            ):
                if submit_decision(inv["checkpoint_id"], "REJECT"):
                    st.warning("Invoice rejected and workflow terminated")
                    st.rerun()
