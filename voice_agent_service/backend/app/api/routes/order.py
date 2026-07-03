from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.postgres import get_db
from app.repositories.order_repository import OrderRepository
from app.services.order.order_service import OrderService

router = APIRouter(
    prefix="/orders",
    tags=["Orders"],
)


@router.get("/{order_number}")
def get_order(
    order_number: str,
    db: Session = Depends(get_db),
):

    repository = OrderRepository(db)

    service = OrderService(repository)

    result = service.get_order_status(order_number)

    if result is None:
        return {
            "success": False,
            "message": "Order not found",
        }

    return {
        "success": True,
        "data": result,
    }
