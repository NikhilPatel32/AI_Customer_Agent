from app.ai.graph.state import AgentState

ESCALATION_SENTIMENTS = {"angry"}


async def escalation_node(state: AgentState) -> AgentState:
    """
    Decides whether this call needs to be handed off to a human agent,
    and if so, builds the context package the human agent will see.
    """

    sentiment = state.get("current_sentiment")
    turn_count = state.get("turn_count", 1)
    tool_result = state.get("tool_result")

    escalate = False
    reason = None

    if sentiment in ESCALATION_SENTIMENTS:
        escalate = True
        reason = "Customer sentiment is angry."

    elif sentiment == "negative" and turn_count >= 4:
        escalate = True
        reason = "Customer has remained frustrated across multiple turns."

    elif isinstance(tool_result, dict) and tool_result.get("error") and turn_count >= 3:
        escalate = True
        reason = "Unable to resolve the customer's issue automatically."

    state["escalation_required"] = escalate

    if escalate:
        state["handoff_context"] = {
            "customer": state.get("customer"),
            "order": state.get("order"),
            "intent": state.get("current_intent"),
            "sentiment": sentiment,
            "turn_count": turn_count,
            "tool_result": tool_result,
            "reason": reason,
        }

    state["last_node"] = "escalation_node"

    return state
