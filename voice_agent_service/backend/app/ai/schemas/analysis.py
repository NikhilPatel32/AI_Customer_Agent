from typing import Any, Literal

from pydantic import BaseModel, Field


class AnalysisResult(BaseModel):

    language: Literal[
        "english",
        "hindi",
        "bengali",
    ]

    intent: Literal[
        "order_status",
        "return_refund",
        "payment_issue",
        "delivery_complaint",
        "product_query",
        "small_talk",
        "unknown",
    ]

    sentiment: Literal[
        "positive",
        "neutral",
        "negative",
        "angry",
    ]

    confidence: float = Field(
        ge=0,
        le=1,
    )

    extracted_entities: dict[str, Any] = Field(default_factory=dict)
