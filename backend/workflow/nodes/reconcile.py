# backend/workflow/nodes/reconcile.py

from workflow.state import InvoiceState


def reconcile_node(state: InvoiceState) -> InvoiceState:
    """
    RECONCILE node
    - Executed only after human approval
    - Clears HITL flags
    - Prepares invoice for posting
    """

    state.add_history("RECONCILE: Human approved invoice, reconciling state")

    state.paused = False
    state.status = "RECONCILED"
    state.decision = "ACCEPTED"

    return state


