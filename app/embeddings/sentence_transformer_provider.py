import logging
import time
from sentence_transformers import SentenceTransformer
from app.core.config import settings
from app.embeddings.provider import EmbeddingProvider
logger=logging.getLogger(__name__)

class SentenceTransformerProvider(EmbeddingProvider):
    def __init__(self):
        logger.info(
            "Loading embedding model: %s",
            settings.EMBEDDING_MODEL,
        )

        start = time.perf_counter()

        self.model = SentenceTransformer(
            settings.EMBEDDING_MODEL
        )
        elapsed = time.perf_counter() - start

        logger.info(
            "Embedding model loaded in %.2f seconds",
            elapsed,
        )

    def embed(
        self,
        texts: list[str],
    )  -> list[list[float]]:
        logger.info(
            "Generating embeddings for %s chunks",
            len(texts),
        )
        start = time.perf_counter()

        vectors = self.model.encode(
            texts,
            batch_size=settings.EMBEDDING_BATCH_SIZE,
            show_progress_bar=False,
            convert_to_numpy=True,
        )
        elapsed = time.perf_counter() - start

        logger.info(
            "Generated embeddings in %.2f seconds",
            elapsed,
        )

        return vectors.tolist()    

    def embed_query(
    self,
    text: str,
) -> list[float]:

       logger.info("Generating embedding for query.")

       vector = self.model.encode(
        text,
        convert_to_numpy=True,
    )

       return vector.tolist()