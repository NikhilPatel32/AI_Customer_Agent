from fastapi import APIRouter, Request, Response
from twilio.twiml.voice_response import Gather, VoiceResponse

from app.ai.graph.workflow import run_agent
from app.db.models.customer import Customer
from app.db.postgres import SessionLocal
from app.repositories.conversation_repository import ConversationRepository
from app.repositories.customer_repository import CustomerRepository
from app.repositories.support_call_repository import SupportCallRepository
from app.services.support.support_service import SupportService

router = APIRouter(prefix="/twilio", tags=["Twilio"])


def _find_customer_by_phone(raw_phone: str):
    """
    Twilio sends caller ID in E.164 format (e.g. +919999999999).
    We match on the last 10 digits so it works regardless of how the
    number is stored/entered.
    """
    digits = "".join(ch for ch in raw_phone if ch.isdigit())
    tail = digits[-10:] if len(digits) >= 10 else digits

    db = SessionLocal()
    try:
        customer_repo = CustomerRepository(db)
        customer = customer_repo.get_by_phone(tail)

        if customer is not None:
            return customer

        for candidate in db.query(Customer).all():
            stored_digits = "".join(ch for ch in candidate.phone if ch.isdigit())
            if stored_digits[-10:] == tail:
                return candidate

        return None
    finally:
        db.close()


def _start_call(customer_id: int, language: str = "english") -> int:
    db = SessionLocal()
    try:
        support_service = SupportService(
            SupportCallRepository(db),
            ConversationRepository(db),
        )
        call = support_service.start_call(customer_id=customer_id, language=language)
        return call.id
    finally:
        db.close()


def _xml(response: VoiceResponse) -> Response:
    return Response(content=str(response), media_type="application/xml")


@router.post("/voice")
async def voice_webhook(request: Request):
    """
    Twilio hits this the moment someone calls your Twilio number.
    We identify the caller by phone number, start a support call, and
    ask Twilio to start listening.
    """
    form = await request.form()
    from_number = form.get("From", "")

    response = VoiceResponse()
    customer = _find_customer_by_phone(from_number)

    if customer is None:
        response.say(
            "Sorry, we couldn't find an account for this phone number. "
            "Please call from your registered number. Goodbye."
        )
        response.hangup()
        return _xml(response)

    call_id = _start_call(customer.id)
    first_name = customer.name.split()[0] if customer.name else "there"

    response.say(f"Hi {first_name}, thanks for calling Shop Now support. How can I help you today?")

    gather = Gather(
        input="speech",
        action=f"/api/v1/twilio/gather?call_id={call_id}",
        method="POST",
        speech_timeout="auto",
    )
    response.append(gather)

    response.say("I didn't hear anything. Goodbye.")
    response.hangup()

    return _xml(response)


@router.post("/gather")
async def gather_webhook(request: Request, call_id: int):
    """
    Twilio posts here after transcribing what the caller said.
    We run it through the LangGraph agent and speak the reply back,
    then listen again for the next turn.
    """
    form = await request.form()
    speech_result = form.get("SpeechResult")

    response = VoiceResponse()

    if not speech_result:
        response.say("Sorry, I didn't catch that. Could you say that again?")
        gather = Gather(
            input="speech",
            action=f"/api/v1/twilio/gather?call_id={call_id}",
            method="POST",
            speech_timeout="auto",
        )
        response.append(gather)
        response.say("I still didn't hear anything. Goodbye.")
        response.hangup()
        return _xml(response)

    try:
        result = await run_agent(user_message=speech_result, call_id=call_id)
    except Exception:
        response.say("Sorry, I'm having trouble processing that right now. Let's try again.")
        gather = Gather(
            input="speech",
            action=f"/api/v1/twilio/gather?call_id={call_id}",
            method="POST",
            speech_timeout="auto",
        )
        response.append(gather)
        response.hangup()
        return _xml(response)

    response.say(result["response"])

    if result["escalation_required"]:
        response.say("Please hold while I connect you to a specialist.")
        response.hangup()
    else:
        response.say("Anything else I can help with?")
        gather = Gather(
            input="speech",
            action=f"/api/v1/twilio/gather?call_id={call_id}",
            method="POST",
            speech_timeout="auto",
        )
        response.append(gather)
        response.say("I didn't hear a response. Thanks for calling Shop Now. Goodbye!")
        response.hangup()

    return _xml(response)
