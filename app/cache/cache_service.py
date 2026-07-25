import json
import logging
from app.cache.cache_keys import llm_prompt_key
from app.cache.redis_client import RedisClient
from typing import Any

logger=logging.getLogger(__name__)
class CacheService:
    DEFAULT_TTL=3600
    def __init__(self, redis_client: RedisClient):
        self.redis_client=redis_client
    def get( self, prompt: str)-> Any | None:
        key=llm_prompt_key(prompt)
        cached_data=self.redis_client.get(key)
        if cached_data is None:
            return None
        try:
            return json.loads(cached_data)
        except json.JSONDecodeError:
            logger.exception("Faied to deserialized cached response")
            return None


    def set(self, prompt: str, response):
        key=llm_prompt_key(prompt)    
        try:
            serialized_response=json.dumps(response)
            return self.redis_client.set(key=key, value=serialized_response,ttl=self.DEFAULT_TTL)
        except Exception:
            logger.exception("Failed to serialize response")
            return False

    def delete(self, prompt: str):
        key=llm_prompt_key(prompt)
        return self.redis_client.delete(key)


from app.cache.redis_client import redis_client

cache_service = CacheService(redis_client)