from pydantic import BaseModel
from fastapi import APIRouter, Depends
from app.core.dependencies import get_llm_service
from app.llm.llm_service import LLMService

router=APIRouter(prefix="/chat",
          tags=["Chat"])
class ChatRequest(BaseModel):
    prompt: str

class ChatResponse(BaseModel):
    response: str

@router.post("", response_model=ChatResponse)
def chat(requests: ChatRequest,
         llm_service: LLMService=Depends(get_llm_service)):
         response=llm_service.generate(prompt=requests.prompt)
         return ChatResponse(response=response)
           