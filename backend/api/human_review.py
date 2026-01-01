# backend/api/human_review.py

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
from datetime import datetime
import json

from db.database import get_db
from db.models import Checkpoint
from workflow.state import InvoiceState
from workflow.graph import build_invoice_graph

router = APIRouter()


# ---------- Pydantic Schemas ----------

class PendingCheckpointResponse(BaseModel):
    checkpoint_id: str
    invoice_id: str
    vendor_name: str
    amount: float
    created_at: datetime
    status: str
    reason_for_hold: str
    match_score: int | None = None
    history: List[str] = []


class DecisionRequest(BaseModel):
    checkpoint_id: str
    decision: str  # ACCEPT or REJECT
    reviewer_id: str
    notes: str | None = None


class DecisionResponse(BaseModel):
    checkpoint_id: str
    next_stage: str
    status: str


# ---------- APIs ----------

@router.get("/pending", response_model=List[PendingCheckpointResponse])
def get_pending_checkpoints():
    """
    List all invoices waiting for human review
    """
    db = next(get_db())

    checkpoints = (
        db.query(Checkpoint)
        .filter(Checkpoint.status == "PENDING")
        .order_by(Checkpoint.created_at.desc())
        .all()
    )

    response = []
    for cp in checkpoints:
        state = InvoiceState.parse_raw(cp.state_json)

        response.append(
            PendingCheckpointResponse(
                checkpoint_id=cp.id,
                invoice_id=cp.invoice_id,
                vendor_name=state.vendor_name or "UNKNOWN",
                amount=state.amount or 0.0,
                created_at=cp.created_at,
                status=cp.status,
                reason_for_hold=state.match_reason or "Match failed",
                match_score=state.match_score,
                history=state.history or [],
            )
        )

    return response


@router.post("/decision", response_model=DecisionResponse)
def submit_decision(request: DecisionRequest):
    """
    Accept or Reject a HITL checkpoint
    """
    db = next(get_db())

    checkpoint = (
        db.query(Checkpoint)
        .filter(Checkpoint.id == request.checkpoint_id)
        .first()
    )

    if not checkpoint:
        raise HTTPException(status_code=404, detail="Checkpoint not found")

    if checkpoint.status != "PENDING":
        raise HTTPException(status_code=400, detail="Checkpoint already processed")

    state = InvoiceState.parse_raw(checkpoint.state_json)

    # ---------- REJECT ----------
    if request.decision.upper() == "REJECT":
        checkpoint.status = "REJECTED"
        checkpoint.decision = "REJECT"
        checkpoint.reviewer_id = request.reviewer_id
        checkpoint.reviewed_at = datetime.utcnow()

        state.status = "REJECTED"
        state.terminated = True
        state.decision = "REJECTED"

        checkpoint.state_json = state.json()

        db.commit()

        return DecisionResponse(
            checkpoint_id=checkpoint.id,
            next_stage="TERMINATED",
            status="REJECTED",
        )

    # ---------- ACCEPT ----------
    if request.decision.upper() == "ACCEPT":
        checkpoint.status = "ACCEPTED"
        checkpoint.decision = "ACCEPT"
        checkpoint.reviewer_id = request.reviewer_id
        checkpoint.reviewed_at = datetime.utcnow()

        state.decision = "ACCEPTED"
        state.paused = False
        state.status = "RESUMED"

        # Resume LangGraph from RECONCILE
        graph = build_invoice_graph()
        final_state = graph.invoke(state, start_at="RECONCILE")

        checkpoint.state_json = final_state.json()
        db.commit()

        return DecisionResponse(
            checkpoint_id=checkpoint.id,
            next_stage="RECONCILE",
            status="COMPLETED",
        )

    raise HTTPException(status_code=400, detail="Invalid decision (ACCEPT or REJECT)")
