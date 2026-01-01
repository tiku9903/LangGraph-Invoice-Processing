# backend/workflow/nodes/intake.py

from datetime import datetime
from typing import Dict, Any

from workflow.state import InvoiceState


def intake_node(state: InvoiceState) -> InvoiceState:
    """
    INTAKE node
    - Entry point of the LangGraph
    - Normalizes incoming invoice payload
    - Initializes InvoiceState
    """
    
    # LangGraph converts dict input to state object automatically
    # Check if invoice_id is set (required field)
    if not state.invoice_id:
        raise ValueError("invoice_id is required to start the workflow")
    
    # Ensure status is set if not already
    if not state.status or state.status == "IN_PROGRESS":
        state.status = "IN_PROGRESS"
    
    # Set defaults if not already set
    if state.currency is None:
        state.currency = "INR"
    
    # Initialize timestamps if not set
    if not hasattr(state, 'created_at') or state.created_at is None:
        state.created_at = datetime.utcnow()
    if not hasattr(state, 'updated_at') or state.updated_at is None:
        state.updated_at = datetime.utcnow()
    
    state.add_history("INTAKE: Invoice received and state initialized")
    
    return state







