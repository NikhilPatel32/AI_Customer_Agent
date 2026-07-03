from typing import AsyncIterator

from langchain_core import messages
from langchain_core.messages import BaseMessage
from langchain_google_genai import ChatGoogleGenerativeAI

from app.ai.config import ai_settings
from app.ai.llm.base import BaseLLM


class GeminiLLM(BaseLLM):

    def __init__(self):

        self.client = ChatGoogleGenerativeAI(
            model=ai_settings.gemini_model,
            google_api_key=ai_settings.gemini_api_key,
            temperature=0.2,
        )

    def invoke(
        self,
        messages: list[BaseMessage],
    ):

        return self.client.invoke(messages)

    async def ainvoke(
        self,
        messages: list[BaseMessage],
    ):

        return await self.client.ainvoke(messages)

    async def astream(
        self,
        messages: list[BaseMessage],
    ) -> AsyncIterator[str]:

        async for chunk in self.client.astream(messages):

            if chunk.content:
                yield chunk.content

    async def astructured(
        self,
        messages,
        schema,
    ):

        structured = self.client.with_structured_output(schema)

        return await structured.ainvoke(messages)
