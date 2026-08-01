from abc import ABC,abstractmethod
from app.document.models import DocumentChunk

class VectorStoreProvider(ABC):


    @abstractmethod
    def add(self, chunks: list[DocumentChunk]):  
        pass
    
    @abstractmethod
    def search(self, embedding: list[float], top_k:int):
        pass

    @abstractmethod
    def delete_document(self, document_id: str):
        pass