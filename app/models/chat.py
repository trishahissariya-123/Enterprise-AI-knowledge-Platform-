from pydantic import BaseModel

class ChatResponse(BaseModel):
    response: str
    provider: str
    cache_hit: bool
    latency_ms: int
    request_id : str
