import logging
from app.core.config import settings
from redis import Redis
from redis.connection import ConnectionPool
from redis.exception import RedisError
logger= logging.getLogger(__name__)

class RedisClient:
    def __init__(self):
        self.pool=ConnectionPool(host=settings.REDIS_HOST,
                       port=settings.REDIS_PORT,
                       db=settings.REDIS_DB,
                       password=settings.REDIS_PASSWORD, 
                       decode_response=True)
        self.client=Redis(connection_pool=self.pool)

    def get(self,key:str):
        try: 
            return self.client.get(key)
        except RedisError as e:
              logger.exception(f"Redis GET failed for key= {key}:{e}") 
              return None
         
            
     
    def set(self,key:str, value:str, ttl: int | None=None):
        try:     
             self.client.set(key,value)
        except RedisError as e:
            logger.exception(f"Redis SET failed for key={key}: {e}")
            return False
                  
     
    def delete(self, key:str):
        try:     
             self.client.delete(key)
        except RedisError as e:
            logger.exception(f"Redis DELETE failed for key={key}: {e}")
            return 0     
     
    def exists(self, key:str):
        try:     
             return bool(self.client.exists(key))
        except RedisError as e:
            logger.exception(f"Redis EXISTS failed for key={key}: {e}")
            return False
     
    def ping(self):
        try:    
            self.client.ping()     
        except RedisError as e:
            logger.exception(f"Redis PING failed: {e}")
            return False              
       

redis_client=RedisClient()


