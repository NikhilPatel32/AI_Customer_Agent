from langchain_core.messages import HumanMessage, SystemMessage

from app.ai.graph.state import AgentState
from app.ai.llm.manager import llm
from app.ai.prompts.analysis_prompt import ANALYSIS_PROMPT
from app.ai.schemas.analysis import AnalysisResult

MAX_HISTORY = 8


async def analysis_node(state: AgentState) -> AgentState:
    """
    Performs language detection, intent classification,
    and sentiment analysis in a single LLM call.
    """

    conversation = state["messages"][-MAX_HISTORY:]

    messages = [
        SystemMessage(content=ANALYSIS_PROMPT),
        *conversation,
    ]

    result: AnalysisResult = await llm.astructured(
        messages=messages,
        schema=AnalysisResult,
    )

    state["language"] = result.language

    state["current_intent"] = result.intent

    state["current_sentiment"] = result.sentiment

    state["analysis_confidence"] = result.confidence

    state["entities"] = result.extracted_entities

    state["last_node"] = "analysis_node"

    return state
