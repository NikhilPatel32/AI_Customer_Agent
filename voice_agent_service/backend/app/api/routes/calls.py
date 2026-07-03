from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.ai.graph.workflow import run_agent
from app.core.exceptions import APIException
from app.db.postgres import get_db
from app.repositories.conversation_repository import ConversationRepository
from app.repositories.customer_repository import CustomerRepository
from app.repositories.support_call_repository import SupportCallRepository
from app.services.support.support_service import SupportService

router = APIRouter(prefix="/calls", tags=["Calls"])


class StartCallRequest(BaseModel):
    phone: str
    language: str = "english"


class MessageRequest(BaseModel):
    message: str


@router.post("")
def start_call(
    payload: StartCallRequest,
    db: Session = Depends(get_db),
):
    """
    Starts a new support call for an existing customer (seed the DB first)
    and returns a call_id to use for subsequent /calls/{call_id}/message
    or ws/{call_id} turns.
    """

    customer_repo = CustomerRepository(db)
    customer = customer_repo.get_by_phone(payload.phone)

    if customer is None:
        raise APIException(
            status_code=404,
            message="Customer not found. Run the seed script first.",
        )

    support_service = SupportService(
        SupportCallRepository(db),
        ConversationRepository(db),
    )

    call = support_service.start_call(
        customer_id=customer.id,
        language=payload.language,
    )

    return {
        "success": True,
        "call_id": call.id,
        "customer": {"id": customer.id, "name": customer.name},
    }


@router.post("/{call_id}/message")
async def send_message(
    call_id: int,
    payload: MessageRequest,
):
    """
    Sends one customer message through the LangGraph agent for the
    given call and returns the agent's reply plus analysis metadata.
    """

    result = await run_agent(
        user_message=payload.message,
        call_id=call_id,
    )

    return {"success": True, **result}
