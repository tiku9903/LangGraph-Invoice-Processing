# backend/mcp/common.py

from typing import Dict


class CommonMCPClient:
    """
    COMMON MCP client
    - Internal, non-external operations
    """

    def parse_invoice(self, raw_text: str) -> Dict:
        """
        Simulates NLP parsing of invoice text.
        """
        return {
            "vendor_name": "Demo Vendor Pvt Ltd",
            "amount": 12500.50,
            "po_number": "PO-12345",
        }

    def normalize_vendor_name(self, vendor_name: str) -> str:
        """
        Normalize vendor name to a canonical form.
        """
        if not vendor_name:
            return "UNKNOWN_VENDOR"
        return vendor_name.strip().upper()

    def send_notification(self, message: str) -> None:
        """
        Simulates notification delivery.
        """
        print(f"[NOTIFICATION] {message}")
