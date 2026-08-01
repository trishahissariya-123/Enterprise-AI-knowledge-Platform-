from fastapi import APIRouter, Depends, Request
from app.core.dependencies import get_llm_service
from app.llm.llm_service import LLMService
from app.schemas.chat import ChatResponse, ChatRequest
from app.retrieval.retrieval_service import retrieval_service
from app.conversation.service import conversation_service

router=APIRouter(prefix="/chat",
          tags=["Chat"])



@router.post("", response_model=ChatResponse)
def chat( http_request: Request,
         request: ChatRequest,
         llm_service: LLMService=Depends(get_llm_service))-> ChatResponse:
         if request.conversation_id:
             conversation_service.save_message(
             conversation_id=request.conversation_id,
             role="user",
             content=request.prompt,
    )
         return llm_service.generate(
    request_id=http_request.state.request_id,
    conversation_id=request.conversation_id,
    prompt=request.prompt,
)
         
@router.post("/retrieve")
def retrieve(request: ChatRequest):

    results = retrieval_service.retrieve(
        question=request.prompt,
    )

    response = []

    for result in results:

        response.append(
            {
                "distance": result.distance,
                "text": result.record.chunk.text[:300],
            }
        )

    return response           