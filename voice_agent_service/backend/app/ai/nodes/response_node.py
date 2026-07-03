from langchain_core.messages import SystemMessage

from app.ai.graph.state import AgentState
from app.ai.llm.manager import llm
from app.ai.prompts.response_prompt import RESPONSE_PROMPT


async def response_node(
    state: AgentState,
) -> AgentState:
    """
    Generates the spoken/typed reply, grounded in whatever the
    tool_router actually fetched from the database. This is what
    stops the model from inventing order/payment/delivery details.
    """

    context_lines = [RESPONSE_PROMPT]

    if state.get("customer"):
        context_lines.append(f"Known customer: {state['customer']}")

    if state.get("order"):
        context_lines.append(f"Order on file: {state['order']}")

    if state.get("tool_result") is not None:
        context_lines.append(f"Tool result (ground your answer in this): {state['tool_result']}")

    if state.get("escalation_required"):
        context_lines.append(
            "This call is being escalated to a human agent. "
            "Let the customer know, warmly, that you're connecting them to a specialist."
        )

    context_message = SystemMessage(content="\n\n".join(context_lines))

    messages = [context_message, *state["messages"]]

    response = await llm.ainvoke(messages)

    state["messages"].append(response)
    state["response"] = response.content
    state["last_node"] = "response_node"

    return state
