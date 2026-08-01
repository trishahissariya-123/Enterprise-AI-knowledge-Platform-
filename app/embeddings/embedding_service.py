import logging
from app.core.config import settings
from app.document.models import DocumentChunk
from app.embeddings.sentence_transformer_provider import SentenceTransformerProvider
logger=logging.getLogger(__name__)

class EmbeddingService:
    def __init__(self):
        self.provider=SentenceTransformerProvider()
        self.batch_size=settings.EMBEDDING_BATCH_SIZE

    def generate(self,
                 chunks: list[DocumentChunk]) -> list[DocumentChunk]:
        logger.info(
            "Generating embeddings for %s chunks",
            len(chunks),
        )
        for batch_start in range(0, len(chunks), self.batch_size):
             batch = chunks[
                batch_start: batch_start + self.batch_size
            ]
             texts = [
                chunk.text
                for chunk in batch
            ]
             vectors = self.provider.embed(texts)
             for chunk, vector in zip(batch, vectors):

                 chunk.embedding = vector
             
             logger.info(
                "Embedded %s/%s chunks",
                min(batch_start + self.batch_size, len(chunks)),
                len(chunks),
            )    
             logger.info("Embedding generation completed.")

        return chunks

    def embed_query(
    self,
    text: str,
) -> list[float]:

      return self.provider.embed_query(text)    


embedding_service = EmbeddingService()