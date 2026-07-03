from typing import Literal

from pydantic import BaseModel, Field


class SentimentResult(BaseModel):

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
