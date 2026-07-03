from langchain_core.messages import HumanMessage

from app.ai.graph.builder import build_graph

graph = build_graph()


async def run_agent(
    user_message: str,
    call_id: int | None = None,
    customer_id: int | None = None,
    language: str = "en",
):
    state = {
        "call_id": call_id,
        "customer_id": customer_id,
        "language": language,
        "messages": [HumanMessage(content=user_message)],
        "current_intent": None,
        "current_sentiment": "neutral",
        "customer": None,
        "order": None,
        "tool_result": None,
        "selected_tool": None,
        "entities": {},
        "analysis_confidence": 0.0,
        "response": "",
        "escalation_required": False,
        "handoff_context": None,
        "summary": None,
        "started_at": None,
        "turn_count": 1,
        "last_node": None,
        "status": "ACTIVE",
    }

    result = await graph.ainvoke(state)

    return {
        "response": result["response"],
        "intent": result["current_intent"],
        "sentiment": result["current_sentiment"],
        "language": result["language"],
        "customer": result["customer"],
        "order": result["order"],
        "selected_tool": result["selected_tool"],
        "tool_result": result["tool_result"],
        "escalation_required": result["escalation_required"],
        "handoff_context": result["handoff_context"],
        "status": result["status"],
    }
