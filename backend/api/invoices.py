# backend/api/invoices.py

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
import asyncio
from concurrent.futures import ThreadPoolExecutor

from workflow.graph import build_invoice_graph
from workflow.state import InvoiceState

router = APIRouter()


# ---------- Pydantic Schemas ----------

class InvoiceCreateRequest(BaseModel):
    invoice_id: str
    vendor_name: str
    amount: float
    po_number: Optional[str] = None
    currency: Optional[str] = "INR"


class InvoiceCreateResponse(BaseModel):
    success: bool
    message: str
    invoice_id: str
    status: str


# ---------- APIs ----------

@router.post("/create", response_model=InvoiceCreateResponse)
async def create_invoice(request: InvoiceCreateRequest):
    """
    Create and process a new invoice through the workflow
    """
    try:
        # Build the input payload
        input_payload = {
            "invoice_id": request.invoice_id,
            "vendor_name": request.vendor_name,
            "amount": request.amount,
            "po_number": request.po_number,
            "currency": request.currency or "INR",
        }

        # Build graph
        graph = build_invoice_graph()

        # Run the workflow in a thread pool to avoid blocking
        loop = asyncio.get_event_loop()
        with ThreadPoolExecutor() as executor:
            result = await loop.run_in_executor(
                executor,
                lambda: graph.invoke(input_payload)
            )

        # Convert dict to InvoiceState if needed
        if isinstance(result, dict):
            final_state = InvoiceState(**result)
        else:
            final_state = result

        return InvoiceCreateResponse(
            success=True,
            message="Invoice processed successfully",
            invoice_id=final_state.invoice_id,
            status=final_state.status,
        )

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing invoice: {str(exc)}"
        )

