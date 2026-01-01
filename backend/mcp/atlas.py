# backend/mcp/atlas.py

from typing import Dict
import random


class AtlasMCPClient:
    """
    ATLAS MCP client
    - Represents external systems (ERP, vendor enrichment, payments)
    - Fully mocked for demo & local development
    """

    def enrich_vendor(self, vendor_name: str) -> Dict:
        """
        Simulate vendor enrichment from an external system.
        """
        return {
            "vendor_name": vendor_name,
            "risk_level": random.choice(["LOW", "MEDIUM", "HIGH"]),
            "credit_rating": random.choice(["A", "B", "C"]),
        }

    def fetch_po_details(self, po_number: str, vendor_name: str) -> Dict:
        """
        Simulate fetching PO details from ERP.
        """
        return {
            "po_number": po_number,
            "vendor_name": vendor_name,
            "expected_amount": round(random.uniform(1000, 50000), 2),
            "currency": "INR",
        }

    def post_invoice(self, invoice_id: str, amount: float, vendor_name: str) -> None:
        """
        Simulate posting an invoice to ERP / finance system.
        """
        print(
            f"[ERP POST] Invoice {invoice_id} | "
            f"Vendor={vendor_name} | Amount={amount}"
        )
