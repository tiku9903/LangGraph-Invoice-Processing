# backend/workflow/nodes/understand.py

import random
from workflow.state import InvoiceState
from bigtool.picker import BigtoolPicker
from mcp.common import CommonMCPClient


def understand_node(state: InvoiceState) -> InvoiceState:
    """
    UNDERSTAND node
    - Simulates OCR & document understanding
    - Extracts structured invoice fields
    """

    state.add_history("UNDERSTAND: Starting OCR and document parsing")

    # Initialize helpers
    picker = BigtoolPicker()
    common_mcp = CommonMCPClient()

    # Select OCR tool (simulated)
    ocr_tool = picker.select("ocr", context={"source": "invoice_pdf"})
    state.add_history(f"UNDERSTAND: OCR tool selected -> {ocr_tool}")

    # Simulated OCR output
    parsed = common_mcp.parse_invoice(
        raw_text="Sample OCR text from invoice document"
    )

    # Fill missing fields if not already set
    state.vendor_name = state.vendor_name or parsed.get("vendor_name", "Demo Vendor Pvt Ltd")
    state.amount = state.amount or parsed.get("amount", round(random.uniform(1000, 50000), 2))
    state.po_number = state.po_number or parsed.get("po_number", "PO-12345")

    state.add_history(
        f"UNDERSTAND: Parsed vendor={state.vendor_name}, amount={state.amount}, po={state.po_number}"
    )

    return state


