from langgraph.graph import START, END, StateGraph

from app.ai.graph.state import AgentState
from app.ai.nodes.analysis_node import analysis_node
from app.ai.nodes.customer_lookup_node import customer_lookup_node
from app.ai.nodes.escalation_node import escalation_node
from app.ai.nodes.load_session_node import load_session_node
from app.ai.nodes.response_node import response_node
from app.ai.nodes.save_session_node import save_session_node
from app.ai.nodes.start_node import start_node
from app.ai.nodes.tool_router_node import tool_router_node


def build_graph():

    graph = StateGraph(AgentState)

    graph.add_node("start", start_node)
    graph.add_node("load_session", load_session_node)
    graph.add_node("analysis", analysis_node)
    graph.add_node("customer_lookup", customer_lookup_node)
    graph.add_node("tool_router", tool_router_node)
    graph.add_node("escalation", escalation_node)
    graph.add_node("response", response_node)
    graph.add_node("save_session", save_session_node)

    graph.add_edge(START, "start")
    graph.add_edge("start", "load_session")
    graph.add_edge("load_session", "analysis")
    graph.add_edge("analysis", "customer_lookup")
    graph.add_edge("customer_lookup", "tool_router")
    graph.add_edge("tool_router", "escalation")
    graph.add_edge("escalation", "response")
    graph.add_edge("response", "save_session")
    graph.add_edge("save_session", END)

    return graph.compile()
