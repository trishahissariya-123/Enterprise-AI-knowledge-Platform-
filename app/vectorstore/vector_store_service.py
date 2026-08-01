import logging
from app.document.models import DocumentChunk
from app.vectorstore.faiss_provider import FaissProvider
logger=logging.getLogger(__name__)

class VectorStoreService:
    def __init__(self):
        self.provider=FaissProvider()

    def index_chunks(self, chunks: list[DocumentChunk]):
        logger.info("Adding %s chunks to vector store", len(chunks)) 
        self.provider.add(chunks)   

    def retrieve(self, embedding: list[float], top_k: int=5):
        logger.info("Searching vector store (top_k=%s)", top_k)    
        return self.provider.search(embedding, top_k)
    
    def delete_document(self, document_id: str):
        self.provider.delete_document(document_id)

vector_store_service=VectorStoreService()    