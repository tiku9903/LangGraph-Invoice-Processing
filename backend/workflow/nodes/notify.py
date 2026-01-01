# backend/workflow/nodes/notify.py

from workflow.state import InvoiceState
from mcp.common import CommonMCPClient


def notify_node(state: InvoiceState) -> InvoiceState:
    """
    NOTIFY node
    - Sends notification after successful posting
    """

    state.add_history("NOTIFY: Preparing notification for stakeholders")

    common_mcp = CommonMCPClient()

    # Simulated notification
    common_mcp.send_notification(
        message=(
            f"Invoice {state.invoice_id} for vendor "
            f"{state.vendor_name} has been posted successfully."
        )
    )

    state.add_history("NOTIFY: Stakeholders notified successfully")

    return state

