from app.cache.cache_service import cache_service
from app.llm.llm_service import LLMService
from app.llm.providers.groq_provider import GroqProvider

groq_provider=GroqProvider()
llm_service=LLMService(provider=groq_provider, cache_service=cache_service)

def get_llm_service()-> LLMService:
    return llm_service
