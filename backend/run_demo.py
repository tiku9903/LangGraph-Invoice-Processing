# backend/run_demo.py
import sys
import io

from workflow.graph import build_invoice_graph
from workflow.state import InvoiceState


def run_demo():
    """
    Demo runner
    - Starts invoice workflow
    - Triggers HITL checkpoint on match failure
    """
    # Fix encoding for Windows console to support emojis
    if sys.platform == "win32":
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            # Fallback for older Python versions or if reconfigure fails
            sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

    print("\n🚀 Starting Invoice LangGraph HITL Demo...\n")

    # Sample invoice input (can be modified)
    input_payload = {
        "invoice_id": "INV-DEMO-001",
        "vendor_name": "Demo Vendor Pvt Ltd",
        "amount": 18000.00,
        "po_number": "PO-12345",
        "currency": "INR",
    }

    print("📥 Injecting invoice:", input_payload)

    # Build graph
    graph = build_invoice_graph()

    # Start graph execution
    result = graph.invoke(input_payload)
    
    # Convert dict to InvoiceState if needed (LangGraph may return dict)
    if isinstance(result, dict):
        final_state = InvoiceState(**result)
    else:
        final_state = result

    # Print summary
    print("\n🧾 FINAL WORKFLOW STATE")
    print("=" * 50)
    print(f"Invoice ID   : {final_state.invoice_id}")
    print(f"Status       : {final_state.status}")
    print(f"Match Score  : {final_state.match_score}")
    print(f"Paused       : {final_state.paused}")
    print(f"CheckpointID : {final_state.hitl_checkpoint_id}")
    print("=" * 50)

    print("\n📜 EXECUTION HISTORY")
    for h in final_state.history:
        print(" -", h)

    if final_state.paused:
        print(
            "\n⏸️ Workflow paused for HUMAN REVIEW.\n"
            "👉 Open the frontend dashboard to approve/reject."
        )
    else:
        print("\n✅ Workflow completed without human intervention.")

    print("\n🎯 Demo finished.\n")


# Allow running directly
if __name__ == "__main__":
    run_demo()
