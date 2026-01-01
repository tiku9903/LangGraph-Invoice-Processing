# backend/workflow/nodes/complete.py

from workflow.state import InvoiceState


def complete_node(state: InvoiceState) -> InvoiceState:
    """
    COMPLETE node
    - Terminal node of the workflow
    - Marks invoice processing as finished
    """

    state.status = "COMPLETED"
    state.add_history("COMPLETE: Invoice workflow completed successfully")

    return state


