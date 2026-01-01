# backend/db/models.py

from sqlalchemy import Column, String, Text, DateTime
from datetime import datetime

from db.database import Base


class Checkpoint(Base):
    """
    HITL Checkpoint table
    Stores paused workflow states for human review
    """

    __tablename__ = "checkpoints"

    id = Column(String, primary_key=True, index=True)
    invoice_id = Column(String, index=True, nullable=False)

    # Full serialized InvoiceState (JSON)
    state_json = Column(Text, nullable=False)

    # PENDING | ACCEPTED | REJECTED
    status = Column(String, default="PENDING", index=True)

    reviewer_id = Column(String, nullable=True)
    decision = Column(String, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)
    reviewed_at = Column(DateTime, nullable=True)

    def __repr__(self) -> str:
        return f"<Checkpoint id={self.id} invoice_id={self.invoice_id} status={self.status}>"
