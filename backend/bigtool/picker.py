# backend/bigtool/picker.py

from typing import Dict, Any


class BigtoolPicker:
    """
    Decides which tool implementation to use for a given capability.
    In demo mode, selection is rule-based and deterministic.
    """

    def __init__(self):
        # Registry can be extended later (YAML / DB / Feature flags)
        self.tool_registry = {
            "ocr": ["tesseract_mock", "aws_textract_mock"],
            "vendor_enrichment": ["clearbit_mock", "internal_vendor_db_mock"],
            "erp_connector": ["sap_mock", "oracle_finance_mock"],
            "invoice_posting": ["sap_posting_mock"],
        }

    def select(self, capability: str, context: Dict[str, Any]) -> str:
        """
        Selects a tool based on capability and context.
        Currently deterministic for demo.
        """

        if capability not in self.tool_registry:
            raise ValueError(f"No tools registered for capability '{capability}'")

        tools = self.tool_registry[capability]

        # Simple heuristic example
        if context.get("priority") == "high":
            return tools[0]

        # Default: always return first tool for predictability
        return tools[0]
