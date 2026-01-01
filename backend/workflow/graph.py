# backend/workflow/graph.py

from typing import Callable
from langgraph.graph import StateGraph, END

from workflow.state import InvoiceState

# Import all node functions
from workflow.nodes.intake import intake_node
from workflow.nodes.understand import understand_node
from workflow.nodes.prepare import prepare_node
from workflow.nodes.retrieve import retrieve_node
from workflow.nodes.match_two_way import match_two_way_node
from workflow.nodes.checkpoint_hitl import checkpoint_hitl_node
from workflow.nodes.reconcile import reconcile_node
from workflow.nodes.approve import approve_node
from workflow.nodes.post import post_node
from workflow.nodes.notify import notify_node
from workflow.nodes.complete import complete_node


MATCH_THRESHOLD = 85


def route_after_match(state: InvoiceState) -> str:
    """
    Routing logic after MATCH_TWO_WAY step.
    """
    if state.match_score is None:
        return "CHECKPOINT_HITL"

    if state.match_score < MATCH_THRESHOLD:
        return "CHECKPOINT_HITL"

    return "RECONCILE"


def build_invoice_graph() -> Callable:
    """
    Constructs and compiles the LangGraph workflow.
    Returns a runnable graph.
    """

    builder = StateGraph(InvoiceState)

    # ---- Register nodes ----
    builder.add_node("INTAKE", intake_node)
    builder.add_node("UNDERSTAND", understand_node)
    builder.add_node("PREPARE", prepare_node)
    builder.add_node("RETRIEVE", retrieve_node)
    builder.add_node("MATCH_TWO_WAY", match_two_way_node)
    builder.add_node("CHECKPOINT_HITL", checkpoint_hitl_node)
    builder.add_node("RECONCILE", reconcile_node)
    builder.add_node("APPROVE", approve_node)
    builder.add_node("POST", post_node)
    builder.add_node("NOTIFY", notify_node)
    builder.add_node("COMPLETE", complete_node)

    # ---- Define edges ----
    builder.set_entry_point("INTAKE")

    builder.add_edge("INTAKE", "UNDERSTAND")
    builder.add_edge("UNDERSTAND", "PREPARE")
    builder.add_edge("PREPARE", "RETRIEVE")
    builder.add_edge("RETRIEVE", "MATCH_TWO_WAY")

    # Conditional routing after match
    builder.add_conditional_edges(
        "MATCH_TWO_WAY",
        route_after_match,
        {
            "CHECKPOINT_HITL": "CHECKPOINT_HITL",
            "RECONCILE": "RECONCILE",
        },
    )

    # HITL creates checkpoint and pauses execution (no outgoing edge)
    # Resume will manually re-enter at RECONCILE

    builder.add_edge("RECONCILE", "APPROVE")
    builder.add_edge("APPROVE", "POST")
    builder.add_edge("POST", "NOTIFY")
    builder.add_edge("NOTIFY", "COMPLETE")
    builder.add_edge("COMPLETE", END)

    # ---- Compile graph ----
    graph = builder.compile()

    return graph


