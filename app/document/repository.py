from sqlalchemy.orm import Session
from app.document.entity import DocumentEntity
from uuid import UUID

class DocumentRepository:
    def create(self, db: Session , document: DocumentEntity)-> DocumentEntity | None:
        db.add(document)
        db.commit()
        db.refresh(document)
        return document

    def get_by_id(self, db:Session, document_id: UUID):
        return (db.query(DocumentEntity).filter(DocumentEntity.id==document_id).first())

    def update(self, db: Session,document: DocumentEntity, **kwargs):
        for key, value in kwargs.items():
            setattr(document, key, value)

        db.commit()
        db.refresh(document)
        return document 
            

    def get_all(self, db:Session):
        return (db.query(DocumentEntity).order_by(DocumentEntity.uploaded_at.desc()).all())

    def delete(self, db: Session, document_id):
        document=self.get_by_id(db,document_id)
        if document:
            db.delete(document)
            db.commit()
        return document

document_repository=    DocumentRepository()    