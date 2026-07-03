from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

from app.ai.db_utils import get_session
from app.ai.graph.state import AgentState
from app.ai.nodes.start_node import SYSTEM_PROMPT
from app.repositories.conversation_repository import ConversationRepository
from app.repositories.support_call_repository import SupportCallRepository


async def load_session_node(state: AgentState) -> AgentState:
    """
    Rebuilds the full message history for this call:
        [SystemMessage, ...prior turns from Postgres..., new HumanMessage]

    If no call_id is provided (stateless / smoke-test mode), the
    conversation is just [SystemMessage, new HumanMessage].
    """

    call_id = state.get("call_id")
    incoming_message = state["messages"][-1] if state["messages"] else None

    history_messages: list = []
    customer_id = state.get("customer_id")
    language = state.get("language", "en")
    current_intent = state.get("current_intent")
    current_sentiment = state.get("current_sentiment", "neutral")
    turn_count = 1

    if call_id is not None:
        with get_session() as db:
            call_repo = SupportCallRepository(db)
            message_repo = ConversationRepository(db)

            call = call_repo.get(call_id)

            if call is not None:
                history = message_repo.get_call_messages(call_id)

                for message in history:
                    if message.speaker == "customer":
                        history_messages.append(HumanMessage(content=message.message))
                    else:
                        history_messages.append(AIMessage(content=message.message))

                customer_id = call.customer_id
                language = call.language
                current_intent = call.current_intent
                current_sentiment = call.current_sentiment
                turn_count = (len(history) // 2) + 1

    messages = [SystemMessage(content=SYSTEM_PROMPT), *history_messages]

    if incoming_message is not None:
        messages.append(incoming_message)

    state["messages"] = messages
    state["customer_id"] = customer_id
    state["language"] = language
    state["current_intent"] = current_intent
    state["current_sentiment"] = current_sentiment
    state["turn_count"] = turn_count
    state["last_node"] = "load_session_node"

    return state
