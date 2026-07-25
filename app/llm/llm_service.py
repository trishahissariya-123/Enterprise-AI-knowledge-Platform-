import logging
from app.cache.cache_service import CacheService
from app.llm.providers.base_provider import BaseProvider
logger=logging.getLogger(__name__)

class LLMService:
         """Cordinate cache lookup and LLM generation"""
         def __init__(self,
                    provider: BaseProvider,
                    cache_service: CacheService):
            self.provider=provider
            self.cache_service= cache_service

         def generate(self, prompt: str , system_prompt: str | None= None)-> str:  
              logger.info("Checking cache")
              cached_response=self.cache_service.get(prompt)
              if cached_response:
                   logger.info("Cache Hit")
                   return cached_response
              logger.info("Cache Miss")
              response=self.provider.generate(prompt=prompt, system_prompt=system_prompt)
              self.cache_service.set(prompt=prompt, response=response)
              return response
               
            