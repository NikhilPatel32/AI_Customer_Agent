from abc import ABC, abstractmethod
from typing import AsyncIterator

from langchain_core.messages import AIMessage, BaseMessage


class BaseLLM(ABC):

    @abstractmethod
    def invoke(
        self,
        messages: list[BaseMessage],
    ) -> AIMessage:
        pass

    @abstractmethod
    async def ainvoke(
        self,
        messages: list[BaseMessage],
    ) -> AIMessage:
        pass

    @abstractmethod
    async def astream(
        self,
        messages: list[BaseMessage],
    ) -> AsyncIterator[str]:
        pass

    @abstractmethod
    async def astructured(
        self,
        messages,
        schema,
    ):
        pass
