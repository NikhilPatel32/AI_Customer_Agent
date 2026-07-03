from datetime import datetime

from app.core.exceptions import APIException
from app.db.models.conversation_message import ConversationMessage
from app.repositories.conversation_repository import ConversationRepository
from app.repositories.support_call_repository import SupportCallRepository


class SupportService:

    def __init__(
        self,
        support_repo: SupportCallRepository,
        message_repo: ConversationRepository,
    ):
        self.support_repo = support_repo
        self.message_repo = message_repo

    def start_call(
        self,
        customer_id: int,
        language: str,
    ):

        from app.db.models.support_call import SupportCall

        call = SupportCall(
            customer_id=customer_id,
            language=language,
            current_intent="unknown",
            current_sentiment="neutral",
            summary="",
            escalated=False,
        )

        return self.support_repo.create(call)

    def add_message(
        self,
        call_id: int,
        speaker: str,
        message: str,
        language: str,
        sentiment: str,
    ):

        call = self.support_repo.get(call_id)

        if call is None:
            raise APIException(
                404,
                "Call not found",
            )

        msg = ConversationMessage(
            call_id=call_id,
            speaker=speaker,
            message=message,
            language=language,
            sentiment=sentiment,
        )

        return self.message_repo.create(msg)

    def update_call(
        self,
        call_id: int,
        intent=None,
        sentiment=None,
        summary=None,
        escalated=None,
    ):

        call = self.support_repo.get(call_id)

        if call is None:
            raise APIException(
                404,
                "Call not found",
            )

        if intent is not None:
            call.current_intent = intent

        if sentiment is not None:
            call.current_sentiment = sentiment

        if summary is not None:
            call.summary = summary

        if escalated is not None:
            call.escalated = escalated

        self.support_repo.db.commit()
        self.support_repo.db.refresh(call)

        return call

    def end_call(
        self,
        call_id: int,
    ):

        call = self.support_repo.get(call_id)

        if call is None:
            raise APIException(
                404,
                "Call not found",
            )

        call.ended_at = datetime.utcnow()

        self.support_repo.db.commit()
        self.support_repo.db.refresh(call)

        return call

    def get_messages(
        self,
        call_id: int,
    ):

        return self.message_repo.get_call_messages(call_id)

    def build_handoff_context(
        self,
        customer,
        order,
        call,
    ):

        messages = self.get_messages(call.id)

        sentiment_history = [m.sentiment for m in messages]

        recent_messages = [
            {
                "speaker": m.speaker,
                "message": m.message,
            }
            for m in messages[-6:]
        ]

        tone = "Professional"

        if sentiment_history.count("negative") >= 3:
            tone = "Empathetic"

        if sentiment_history.count("angry") >= 2:
            tone = "Highly Empathetic"

        return {
            "customer_name": customer.name,
            "phone": customer.phone,
            "email": customer.email,
            "order_number": order.order_number if order else None,
            "intent": call.current_intent,
            "summary": call.summary,
            "sentiment_history": sentiment_history,
            "recent_messages": recent_messages,
            "recommended_tone": tone,
        }
