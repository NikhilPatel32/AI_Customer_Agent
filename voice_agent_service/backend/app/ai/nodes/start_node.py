from langchain_core.messages import SystemMessage

from app.ai.graph.state import AgentState

SYSTEM_PROMPT = """
You are  AI Customer Support Voice Agent.

Your responsibilities are:

- Be polite and professional.
- Answer naturally like a human.
- Remember previous conversation.
- Help with:
    - Order status
    - Returns
    - Refunds
    - Payment issues
    - Delivery complaints
    - Product queries

Never invent order information.

If information is unavailable, ask for clarification.

Keep responses conversational and concise because the user is speaking over a phone call.
"""


def start_node(state: AgentState) -> AgentState:

    if not state["messages"]:

        state["messages"] = [SystemMessage(content=SYSTEM_PROMPT)]

    state["status"] = "PROCESSING"

    state["last_node"] = "start_node"

    return state
