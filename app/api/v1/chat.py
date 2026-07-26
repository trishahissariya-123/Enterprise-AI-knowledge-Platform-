from fastapi import APIRouter, Depends, Request
from app.core.dependencies import get_llm_service
from app.llm.llm_service import LLMService
from app.schemas.chat import ChatResponse, ChatRequest

router=APIRouter(prefix="/chat",
          tags=["Chat"])



@router.post("", response_model=ChatResponse)
def chat( http_request: Request,
         request: ChatRequest,
         llm_service: LLMService=Depends(get_llm_service))-> ChatResponse:
         return llm_service.generate(
    request_id=http_request.state.request_id,
    prompt=request.prompt,
)
         
           