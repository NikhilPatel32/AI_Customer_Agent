from pydantic import BaseModel


class OrderStatusResponse(BaseModel):

    order_number: str
    product: str
    status: str
    amount: float
