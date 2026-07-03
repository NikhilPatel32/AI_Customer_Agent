from app.ai.config import ai_settings
from app.ai.llm.base import BaseLLM
from app.ai.llm.gemini_client import GeminiLLM
from app.ai.llm.groq_client import GroqLLM


class LLMFactory:

    @staticmethod
    def create() -> BaseLLM:

        provider = ai_settings.llm_provider.lower()

        if provider == "groq":
            return GroqLLM()

        if provider == "gemini":
            return GeminiLLM()

        raise ValueError(f"Unsupported LLM provider: {provider}")
