from app.ai.db_utils import get_session
from app.ai.graph.state import AgentState
from app.repositories.conversation_repository import ConversationRepository
from app.repositories.support_call_repository import SupportCallRepository
from app.services.support.support_service import SupportService


async def save_session_node(state: AgentState) -> AgentState:
    """
    Persists this turn (customer message + agent reply) and the
    updated call metadata to Postgres, if this conversation is
    tied to a call_id. Stateless calls (call_id=None) are skipped.
    """

    call_id = state.get("call_id")

    if call_id is not None:
        with get_session() as db:
            support_service = SupportService(
                SupportCallRepository(db),
                ConversationRepository(db),
            )

            latest_human_message = None

            for message in reversed(state["messages"][:-1]):
                if message.__class__.__name__ == "HumanMessage":
                    latest_human_message = message
                    break

            if latest_human_message is not None:
                support_service.add_message(
                    call_id=call_id,
                    speaker="customer",
                    message=latest_human_message.content,
                    language=state.get("language", "en"),
                    sentiment=state.get("current_sentiment", "neutral"),
                )

            support_service.add_message(
                call_id=call_id,
                speaker="agent",
                message=state.get("response", ""),
                language=state.get("language", "en"),
                sentiment=state.get("current_sentiment", "neutral"),
            )

            support_service.update_call(
                call_id=call_id,
                intent=state.get("current_intent"),
                sentiment=state.get("current_sentiment"),
                escalated=state.get("escalation_required", False),
            )

    state["status"] = "ESCALATED" if state.get("escalation_required") else "ACTIVE"
    state["last_node"] = "save_session_node"

    return state
