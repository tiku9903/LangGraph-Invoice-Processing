# backend/workflow/nodes/checkpoint_hitl.py

import uuid
from datetime import datetime

from workflow.state import InvoiceState
from db.database import get_db
from db.models import Checkpoint


def checkpoint_hitl_node(state: InvoiceState) -> InvoiceState:
    """
    CHECKPOINT_HITL node
    - Persists workflow state in DB
    - Marks the workflow as PAUSED
    - Execution stops here until human review
    """

    state.add_history("CHECKPOINT_HITL: Creating human-in-the-loop checkpoint")

    checkpoint_id = str(uuid.uuid4())
    state.hitl_checkpoint_id = checkpoint_id
    state.status = "PENDING_REVIEW"
    state.paused = True

    db = next(get_db())

    checkpoint = Checkpoint(
        id=checkpoint_id,
        invoice_id=state.invoice_id,
        state_json=state.json(),
        status="PENDING",
        created_at=datetime.utcnow(),
    )

    db.add(checkpoint)
    db.commit()

    state.add_history(
        f"CHECKPOINT_HITL: Workflow paused and checkpoint {checkpoint_id} saved"
    )

    # IMPORTANT:
    # Do NOT modify state further.
    # LangGraph execution will stop here.
    return state


