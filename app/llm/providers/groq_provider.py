import logging

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_groq import ChatGroq

from app.core.config import settings
from app.llm.providers.base_provider import BaseProvider
from app.core.exceptions import LLMProviderException

logger = logging.getLogger(__name__)


class GroqProvider(BaseProvider):
    """
    Groq implementation of BaseProvider.
    Responsible only for communicating with Groq.
    """

    def __init__(self):
        self.client = ChatGroq(
            api_key=settings.GROQ_API_KEY,
            model=settings.GROQ_MODEL,
            temperature=0.2,
        )

    @property
    def provider_name(self)-> str:
        return "groq"

    @property
    def model_name(self)-> str:
        return settings.GROQ_MODEL

     
    def generate(
        self,
        prompt: str,
        system_prompt: str | None = None,
    ) -> str:
        """
        Generate response from Groq.
        """

        messages = []

        if system_prompt:
            messages.append(SystemMessage(content=system_prompt))

        messages.append(HumanMessage(content=prompt))

        try:
            response = self.client.invoke(messages)

            logger.info("Groq response generated successfully.")

            return response.content

        except Exception:
            logger.exception("Groq Provider Failed")
            raise LLMProviderException()