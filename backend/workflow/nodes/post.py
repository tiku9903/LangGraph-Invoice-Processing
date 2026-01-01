# backend/workflow/nodes/post.py

from workflow.state import InvoiceState
from mcp.atlas import AtlasMCPClient
from bigtool.picker import BigtoolPicker


def post_node(state: InvoiceState) -> InvoiceState:
    """
    POST node
    - Simulates posting invoice to ERP / finance system
    """

    state.add_history("POST: Preparing to post invoice to ERP")

    picker = BigtoolPicker()
    atlas_mcp = AtlasMCPClient()

    posting_tool = picker.select(
        "invoice_posting",
        context={"invoice_id": state.invoice_id}
    )
    state.add_history(f"POST: Posting tool selected -> {posting_tool}")

    # Simulated posting
    atlas_mcp.post_invoice(
        invoice_id=state.invoice_id,
        amount=state.amount,
        vendor_name=state.vendor_name,
    )

    state.add_history("POST: Invoice successfully posted to ERP")

    state.status = "POSTED"

    return state


