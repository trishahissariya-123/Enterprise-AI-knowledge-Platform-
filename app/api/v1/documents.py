from fastapi import APIRouter, Depends, File, UploadFile
from sqlalchemy.orm import Session
from app.database.dependencies import get_db
from app.document.document_service import DocumentService, get_document_service
from app.schemas.document import DocumentResponse
from uuid import UUID 
from fastapi import status

router=APIRouter(prefix="/documents", tags=["Documents"])

@router.post("/upload")
async def upload_document( file: UploadFile = File(...),
                          db: Session= Depends(get_db),
                          document_service: DocumentService = Depends(get_document_service)):
    return await document_service.upload(file, db=db)

@router.get("", response_model=list[DocumentResponse])
def get_document(db: Session= Depends(get_db),
                 document_service: DocumentService= Depends(get_document_service)):
    return document_service.get_all(db)

@router.get("/{document_id}", response_model=DocumentResponse)
def get_document(document_id: UUID, db: Session= Depends(get_db),
                     document_service: DocumentService= Depends(get_document_service)):
                     return document_service.get_by_id(db=db, document_id=document_id)
@router.delete(
    "/{document_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_document(document_id: UUID, 
                    db: Session= Depends(get_db),
                    document_service: DocumentService= Depends(get_document_service),):
          document_service.delete(
        db=db,
        document_id=document_id,
    )