from pydantic  import BaseModel, Field

class ChatRequest(BaseModel):
    prompt:str=Field(...,min_length=1,description="User question", examples=["What is Kafka?"])

class ChatResponse(BaseModel):
    response: str
    provider: str
    model:str
    cache_hit: bool
    latency_ms: int
    request_id : str
