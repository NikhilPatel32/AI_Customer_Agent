from typing import Any, TypedDict

from langchain_core.messages import BaseMessage


class AgentState(TypedDict):
    """
    Shared state across the entire LangGraph workflow.
    Every node reads from and updates this object.
    """

    # -----------------------------
    # Session
    # -----------------------------
    call_id: int | None
    customer_id: int | None
    language: str

    # -----------------------------
    # Conversation
    # -----------------------------
    messages: list[BaseMessage]

    # -----------------------------
    # AI Understanding
    # -----------------------------
    current_intent: str | None
    current_sentiment: str

    # -----------------------------
    # Business Context
    # -----------------------------
    customer: dict[str, Any] | None
    order: dict[str, Any] | None

    tool_result: dict[str, Any] | None
    selected_tool: str | None

    entities: dict[str, Any]

    analysis_confidence: float

    # -----------------------------
    # AI Output
    # -----------------------------
    response: str

    # -----------------------------
    # Escalation
    # -----------------------------
    escalation_required: bool

    handoff_context: dict[str, Any] | None

    # -----------------------------
    # End of Call
    # -----------------------------
    summary: str | None

    # Timing
    started_at: float | None

    # Number of conversation turns
    turn_count: int

    # Last executed graph node
    last_node: str | None

    # Current processing status
    status: str
