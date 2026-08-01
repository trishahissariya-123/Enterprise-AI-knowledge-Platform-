import logging
from app.embeddings.embedding_service import embedding_service
from app.vectorstore.vector_store_service import vector_store_service

logger = logging.getLogger(__name__)

class RetrievalService:
    def retrieve(
        self,
        question: str,
        top_k: int = 5,
    ):
         logger.info("Generating embedding for user question.")
         embedding = embedding_service.embed_query(question)
         logger.info("Searching FAISS.")
         results = vector_store_service.retrieve(
            embedding=embedding,
            top_k=top_k,
        )
         logger.info(
            "Retrieved %s chunks.",
            len(results),
        )

         return results


retrieval_service = RetrievalService()