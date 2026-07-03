from langchain_core.messages import HumanMessage, SystemMessage

from app.ai.graph.state import AgentState
from app.ai.llm.manager import llm
from app.ai.prompts.sentiment_prompt import SENTIMENT_PROMPT
from app.ai.schemas.sentiment import SentimentResult


async def sentiment_node(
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

    result: SentimentResult = await llm.astructured(
        [
            SystemMessage(content=SENTIMENT_PROMPT),
            latest_user_message,
        ],
        SentimentResult,
    )

    state["current_sentiment"] = result.sentiment
    state["last_node"] = "sentiment_node"

    return state
