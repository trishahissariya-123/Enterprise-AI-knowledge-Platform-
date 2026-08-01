from sqlalchemy.orm import Session
import logging
from app.core.config import settings
from app.document.entity import DocumentEntity
from app.document.repository import document_repository
from app.ingestion.document_ingestion_service import document_ingestion_service
from uuid import UUID
from fastapi import HTTPException
from app.vectorstore.vector_store_service import vector_store_service


logger= logging.getLogger(__name__)
class DocumentService:

    async def upload(
        self,
        file,
        db: Session,
    ):

        document = DocumentEntity(
            filename=file.filename,
            content_type=file.content_type,
            file_size=file.size,
            chunk_count=0,
            embedding_model=settings.EMBEDDING_MODEL,
            status="PROCESSING",
        )

        document = document_repository.create(
            db=db,
            document=document,
        )
        try:
            result = await document_ingestion_service.ingest(
            file=file,
            document=document,
        )

            text = result["text"]
            chunks = result["chunks"]

            document_repository.update(
    db=db,
    document=document,
    chunk_count=len(chunks),
    status="INDEXED",
)
    


            return {
              "document_id": str(document.id),
            "filename": document.filename,
            "characters": len(text),
            "total_chunks": len(chunks),
            "embedding_dimension": len(chunks[0].embedding),
            "first_chunk": {
                "chunk_id": chunks[0].chunk_id,
                "characters": chunks[0].character_count,
                "preview": chunks[0].text[:300],
            },
        }
        except Exception:
            logger.exception(
        "Failed to ingest document %s",
        document.filename,
    )
            document_repository.update(
                db=db,
                document=document,
                status="FAILED",
            )

            raise    


    def get_all(self, db: Session):
        return document_repository.get_all(db)

    def get_by_id(self, db: Session, document_id: UUID):
        document= document_repository.get_by_id(db, document_id=document_id)
        if document is None:
            raise HTTPException(status_code=404,
                                detail= "Document not found")
        return document    


    def delete(self, db: Session, document_id: UUID):
        document = document_repository.get_by_id(
        db=db,
        document_id=document_id,
    )
        if document is None:
           raise HTTPException(
            status_code=404,
            detail="Document not found",
        )

        vector_store_service.delete_document(
        document_id=str(document_id))
        document_repository.delete(
        db=db,
        document_id=document_id,
    )
    


document_service=DocumentService() 
def get_document_service():
      return document_service
     