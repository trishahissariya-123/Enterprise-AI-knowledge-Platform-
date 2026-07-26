import logging
import time
from app.cache.cache_service import CacheService
from app.llm.providers.base_provider import BaseProvider
from app.schemas.chat import ChatResponse

logger=logging.getLogger(__name__)

class LLMService:
         """Cordinate cache lookup and LLM generation"""
         def __init__(self,
                    provider: BaseProvider,
                    cache_service: CacheService):
            self.provider=provider
            self.cache_service= cache_service


         def generate(self,  request_id: str,prompt: str , system_prompt: str | None= None)-> ChatResponse:  
                start_time=time.perf_counter()
                logger.info("Request %s -checking cache", request_id)      
                cached_response=self.cache_service.get(prompt)
                latency=int((time.perf_counter()-start_time)*1000)
                if cached_response is not None:
                    logger.info("Request %s - Cache HIT", request_id)
                    return ChatResponse(response=cached_response,
                                 provider=self.provider.model_name,
                                    model=self.provider.model_name,
                                   cache_hit=True,
                                   latency_ms=latency,
                                   request_id=request_id,)
                logger.info("Request %s - Cache MISS", request_id)
            
                response=self.provider.generate(prompt=prompt, system_prompt=system_prompt)
                latency = int((time.perf_counter() - start_time) * 1000)
                self.cache_service.set(prompt=prompt, response=response)
                return ChatResponse(
            response=response,
            provider=self.provider.provider_name,
            model=self.provider.model_name,
            cache_hit=False,
            latency_ms=latency,
            request_id=request_id,
        )
               
            