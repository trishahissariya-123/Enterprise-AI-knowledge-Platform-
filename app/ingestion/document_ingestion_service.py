from app.document.parser import DocumentParser
from app.document.chunker import DocumentChunker
from app.embeddings.embedding_service import embedding_service
from app.vectorstore.vector_store_service import vector_store_service

class DocumentIngestionService:
    def __init__(self):
        self.parser= DocumentParser()
        self.chunker = DocumentChunker()

    async def ingest(self, file, document):
        text=await self.parser.extract_text(file)    
        chunks = self.chunker.split(
    text=text,
    filename=document.filename,
    document_id=str(document.id),
)
        chunks=embedding_service.generate(chunks)
        vector_store_service.index_chunks(chunks)
        return {
            "text": text,
            "chunks":chunks
        }

document_ingestion_service=DocumentIngestionService()    
