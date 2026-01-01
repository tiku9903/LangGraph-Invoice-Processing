# backend/workflow/nodes/retrieve.py

from workflow.state import InvoiceState
from bigtool.picker import BigtoolPicker
from mcp.atlas import AtlasMCPClient


def retrieve_node(state: InvoiceState) -> InvoiceState:
    """
    RETRIEVE node
    - Fetches ERP / PO / GRN details
    - Prepares data for matching step
    """

    state.add_history("RETRIEVE: Fetching ERP data for invoice matching")

    picker = BigtoolPicker()
    atlas_mcp = AtlasMCPClient()

    # Select ERP connector
    erp_tool = picker.select(
        "erp_connector",
        context={
            "vendor": state.vendor_name,
            "po_number": state.po_number,
        },
    )
    state.add_history(f"RETRIEVE: ERP connector selected -> {erp_tool}")

    # Simulated ERP response
    erp_data = atlas_mcp.fetch_po_details(
        po_number=state.po_number,
        vendor_name=state.vendor_name,
    )

    # Attach ERP metadata to history (state kept light for demo)
    state.add_history(
        f"RETRIEVE: ERP data fetched (expected_amount={erp_data.get('expected_amount')})"
    )

    return state

