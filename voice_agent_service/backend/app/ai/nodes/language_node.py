from langchain_core.messages import HumanMessage, SystemMessage

from app.ai.graph.state import AgentState
from app.ai.llm.manager import llm
from app.ai.prompts.language_prompt import LANGUAGE_PROMPT
from app.ai.schemas.language import LanguageResult


async def language_node(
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

    result: LanguageResult = await llm.astructured(
        [
            SystemMessage(content=LANGUAGE_PROMPT),
            latest_user_message,
        ],
        LanguageResult,
    )

    state["language"] = result.language
    state["last_node"] = "language_node"

    return state
