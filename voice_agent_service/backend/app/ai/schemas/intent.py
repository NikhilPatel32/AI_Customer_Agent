from typing import Literal

from pydantic import BaseModel, Field


class IntentResult(BaseModel):

    intent: Literal[
        "order_status",
        "return_refund",
        "payment_issue",
        "delivery_complaint",
        "product_query",
        "small_talk",
        "unknown",
    ]

    confidence: float = Field(
        ge=0,
        le=1,
    )
