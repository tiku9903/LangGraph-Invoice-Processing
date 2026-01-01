# backend/workflow/nodes/prepare.py

from workflow.state import InvoiceState
from bigtool.picker import BigtoolPicker
from mcp.common import CommonMCPClient
from mcp.atlas import AtlasMCPClient


def prepare_node(state: InvoiceState) -> InvoiceState:
    """
    PREPARE node
    - Normalizes vendor name
    - Enriches vendor information
    """

    state.add_history("PREPARE: Normalizing and enriching vendor data")

    picker = BigtoolPicker()
    common_mcp = CommonMCPClient()
    atlas_mcp = AtlasMCPClient()

    # Normalize vendor name (COMMON MCP)
    normalized_vendor = common_mcp.normalize_vendor_name(state.vendor_name)
    state.vendor_name = normalized_vendor

    state.add_history(f"PREPARE: Normalized vendor name -> {normalized_vendor}")

    # Select enrichment tool
    enrichment_tool = picker.select("vendor_enrichment", context={"vendor": state.vendor_name})
    state.add_history(f"PREPARE: Enrichment tool selected -> {enrichment_tool}")

    # Simulated enrichment
    vendor_profile = atlas_mcp.enrich_vendor(state.vendor_name)

    # (For demo, we just log enrichment info)
    state.add_history(
        f"PREPARE: Vendor enrichment completed (risk={vendor_profile.get('risk_level')})"
    )

    return state



