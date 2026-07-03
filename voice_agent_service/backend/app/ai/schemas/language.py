from typing import Literal

from pydantic import BaseModel, Field


class LanguageResult(BaseModel):

    language: Literal[
        "english",
        "hindi",
        "bengali",
    ] = Field(description="Detected language.")

    confidence: float = Field(
        ge=0,
        le=1,
    )
