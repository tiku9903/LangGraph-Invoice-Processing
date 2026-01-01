# backend/workflow/state.py

from typing import Optional, List
from pydantic import BaseModel, Field
from datetime import datetime


class InvoiceState(BaseModel):
    """
    Shared state passed across all LangGraph nodes.
    This object is serialized/deserialized during checkpointing.
    """

    # --- Core identifiers ---
    invoice_id: str
    status: str = "IN_PROGRESS"

    # --- Invoice fields ---
    vendor_name: Optional[str] = None
    amount: Optional[float] = None
    po_number: Optional[str] = None
    currency: Optional[str] = "INR"

    # --- Matching ---
    match_score: Optional[int] = None
    match_reason: Optional[str] = None

    # --- HITL ---
    hitl_checkpoint_id: Optional[str] = None  # Renamed from checkpoint_id (reserved in LangGraph)
    reviewer_id: Optional[str] = None
    decision: Optional[str] = None
    review_notes: Optional[str] = None

    # --- Control flags ---
    paused: bool = False
    terminated: bool = False

    # --- Metadata ---
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # --- Execution history ---
    history: List[str] = Field(default_factory=list)

    def add_history(self, step: str) -> None:
        """
        Append an execution step to history with timestamp.
        """
        ts = datetime.utcnow().isoformat()
        self.history.append(f"{ts} :: {step}")
        self.updated_at = datetime.utcnow()

    class Config:
        orm_mode = True
        arbitrary_types_allowed = True


