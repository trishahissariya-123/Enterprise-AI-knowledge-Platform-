import logging
import time
from app.cache.cache_service import CacheService
from app.llm.providers.base_provider import BaseProvider
from app.schemas.chat import ChatResponse
from app.retrieval.retrieval_service import retrieval_service
from app.rag.prompt_builder import prompt_builder
from app.schemas.source import SourceResponse
from app.conversation.service import conversation_service
from app.conversation.prompt_builder import conversation_prompt_builder

logger=logging.getLogger(__name__)

class LLMService:
         """Cordinate cache lookup and LLM generation"""
         def __init__(self,
                    provider: BaseProvider,
                    cache_service: CacheService):
            self.provider=provider
            self.cache_service= cache_service


         def generate(self,  request_id: str,conversation_id,prompt: str , system_prompt: str | None= None)-> ChatResponse:  
                start_time=time.perf_counter()
                logger.info("Request %s -checking cache", request_id)      
                cached_response=self.cache_service.get(prompt)
                latency=int((time.perf_counter()-start_time)*1000)
                if cached_response is not None:
                    logger.info("Request %s - Cache HIT", request_id)
                    return ChatResponse(response=cached_response["response"],
                                 provider=self.provider.provider_name,
                                    model=self.provider.model_name,
                                   cache_hit=True,
                                   latency_ms=latency,
                                   request_id=request_id,
                                    sources=[
            SourceResponse(**source)
            for source in cached_response["sources"]
        ],)
                logger.info("Request %s - Cache MISS", request_id)
            
                #response=self.provider.generate(prompt=prompt, system_prompt=system_prompt)
                history = conversation_service.get_messages(
    conversation_id
)
                conversation_service.save_message(
    conversation_id=conversation_id,
    role="user",
    content=prompt,
)
                conversation_prompt = conversation_prompt_builder.build(
                    messages=history,
                    current_question=prompt,
                )

    
                results = retrieval_service.retrieve( question=conversation_prompt,)

                sources = []

                for result in results:

                  sources.append(
        SourceResponse(
            filename=result.record.filename,
            chunk_id=result.record.chunk.chunk_id,
            page_number=result.record.page_number,
        )
    )



                if results:
                  final_prompt = prompt_builder.build(question=prompt,results=results, )
                else:
                    final_prompt = prompt

                response = self.provider.generate( prompt=final_prompt, system_prompt=system_prompt,)
                conversation_service.save_message(
    conversation_id=conversation_id,
    role="assistant",
    content=response,
)
                logger.info(
    "Request %s - Retrieved %s chunks",
    request_id,
    len(results),
)
                latency = int((time.perf_counter() - start_time) * 1000)

                cached_object = {
    "response": response,
    "sources": [
        source.model_dump()
        for source in sources
    ],
}

                self.cache_service.set(prompt=prompt,response=cached_object,)

              
                return ChatResponse(
    response=response,
    provider=self.provider.provider_name,
    model=self.provider.model_name,
    cache_hit=False,
    latency_ms=latency,
    request_id=request_id,
    sources=sources,
)
               
            