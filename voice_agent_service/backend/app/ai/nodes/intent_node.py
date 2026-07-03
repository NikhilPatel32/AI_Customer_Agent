from langchain_core.messages import HumanMessage, SystemMessage

from app.ai.graph.state import AgentState
from app.ai.llm.manager import llm
from app.ai.prompts.intent_prompt import INTENT_PROMPT
from app.ai.schemas.intent import IntentResult


async def intent_node(
    state: AgentState,
) -> AgentState:

    latest_user_message = next(
        (
            message
            for message in reversed(state["messages"])
            if isinstance(message, HumanMessage)
        ),
        None,
    )

    if latest_user_message is None:
        return state

    result: IntentResult = await llm.astructured(
        [
            SystemMessage(content=INTENT_PROMPT),
            latest_user_message,
        ],
        IntentResult,
    )

    state["current_intent"] = result.intent
    state["last_node"] = "intent_node"

    return state
