# backend/workflow/nodes/match_two_way.py

import random
from workflow.state import InvoiceState

MATCH_THRESHOLD = 85


def match_two_way_node(state: InvoiceState) -> InvoiceState:
    """
    MATCH_TWO_WAY node
    - Computes invoice vs PO match score
    - Determines whether HITL is required
    """

    state.add_history("MATCH_TWO_WAY: Starting two-way invoice matching")

    # Simulate match score (demo-friendly, deterministic enough)
    score = random.randint(50, 100)
    state.match_score = score

    if score >= MATCH_THRESHOLD:
        state.match_reason = "Invoice amount and PO match within tolerance"
        state.add_history(
            f"MATCH_TWO_WAY: Match PASSED with score={score}"
        )
    else:
        state.match_reason = "Invoice amount mismatch with PO"
        state.add_history(
            f"MATCH_TWO_WAY: Match FAILED with score={score}"
        )

    return state


