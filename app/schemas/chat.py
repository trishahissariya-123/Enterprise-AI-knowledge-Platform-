from pydantic  import BaseModel, Field
from app.schemas.source import SourceResponse
from typing import Optional

class ChatRequest(BaseModel):
    prompt:str=Field(...,min_length=1,description="User question", examples=["What is Kafka?"])
    conversation_id: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    provider: str
    model:str
    cache_hit: bool
    latency_ms: int
    request_id : str
    sources: list[SourceResponse] = []
