# backend/workflow/nodes/approve.py

from workflow.state import InvoiceState
from mcp.common import CommonMCPClient


def approve_node(state: InvoiceState) -> InvoiceState:
    """
    APPROVE node (Stage 9)
    - Applies invoice approval policy
    - Auto-approves or escalates based on invoice amount + rules
    - Deterministic stage
    """
    
    state.add_history("APPROVE: Applying invoice approval policy")
    
    common_mcp = CommonMCPClient()
    
    # Approval policy logic
    # Auto-approve if amount < threshold, otherwise mark for escalation
    APPROVAL_THRESHOLD = 50000.0  # Example threshold
    
    if state.amount and state.amount < APPROVAL_THRESHOLD:
        state.status = "APPROVED"
        state.add_history(f"APPROVE: Auto-approved (amount={state.amount} < threshold={APPROVAL_THRESHOLD})")
    else:
        state.status = "REQUIRES_ESCALATION"
        state.add_history(f"APPROVE: Requires escalation (amount={state.amount} >= threshold={APPROVAL_THRESHOLD})")
    
    return state

