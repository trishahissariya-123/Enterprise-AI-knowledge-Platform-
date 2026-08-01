import uuid
from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import func
from app.database.base import Base

class DocumentEntity(Base):
    __tablename__="documents"
    id=Column(UUID(as_uuid= True), primary_key=True,default=uuid.uuid4)
    filename =Column(String, nullable= False)
    content_type=Column(String, nullable= False)
    file_size =Column(Integer, nullable= False)
    chunk_count=Column(Integer, nullable=False)
    embedding_model= Column(String, nullable=False)
    status= Column(String(20) , nullable = False, default="PROCESSING")
    uploaded_at=Column(DateTime(timezone=True),server_default=func.now())
    

