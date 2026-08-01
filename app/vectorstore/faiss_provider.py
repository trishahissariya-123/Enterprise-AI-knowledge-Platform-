import logging

import faiss
import numpy as np

from app.document.models import DocumentChunk
from app.vectorstore.models import VectorRecord
from app.vectorstore.persistence_service import persistence_service
from app.vectorstore.provider import VectorStoreProvider
from app.retrieval.models import RetrievalResult

logger = logging.getLogger(__name__)


class FaissProvider(VectorStoreProvider):

    def __init__(self):

        # Load FAISS index if present
        loaded_index = persistence_service.load_index()

        if loaded_index is not None:
            self.index = loaded_index
            logger.info("Loaded existing FAISS index.")
        else:
            # Default embedding dimension
            self.index = faiss.IndexFlatL2(384)
            logger.info("Created new FAISS index.")

        # Load metadata
        self.vector_records: dict[int, VectorRecord] = {}

        raw_metadata = persistence_service.load_metadata()

        for vector_id, record in raw_metadata.items():
            self.vector_records[int(vector_id)] = VectorRecord.from_dict(record)

        # Continue IDs after restart
        if self.vector_records:
            self.next_id = max(self.vector_records.keys()) + 1
        else:
            self.next_id = 0

        logger.info(
            "Loaded %s vector records.",
            len(self.vector_records),
        )

    def add(
        self,
        chunks: list[DocumentChunk],
    ):

        if not chunks:
            logger.warning("No chunks received for indexing.")
            return

        vectors = np.array(
            [chunk.embedding for chunk in chunks],
            dtype="float32",
        )

        self.index.add(vectors)

        for chunk in chunks:

            record = VectorRecord(
                vector_id=self.next_id,
                chunk=chunk,
                filename=chunk.filename,
    page_number=chunk.page_number,
    document_id=chunk.document_id,
            )

            self.vector_records[self.next_id] = record

            self.next_id += 1

        # Persist FAISS index
        persistence_service.save_index(self.index)
        self._save_metadata()
        logger.info(
            "Added %s vectors. Total vectors=%s",
            len(chunks),
            self.index.ntotal,
        )

    def search(
        self,
        embedding: list[float],
        top_k: int = 5,
    ):

        if self.index.ntotal == 0:

            logger.warning("FAISS index is empty.")

            return []

        query = np.array(
            [embedding],
            dtype="float32",
        )

        distances, indices = self.index.search(
            query,
            top_k,
        )

        results = []

        for distance, index in zip(
            distances[0],
            indices[0],
        ):

            if index == -1:
                continue

            record = self.vector_records.get(index)

            if record is None:
                continue

            results.append(
    RetrievalResult(
        record=record,
        distance=float(distance),
    )
)
        logger.info(
            "Retrieved %s chunks from FAISS.",
            len(results),
        )

        return results


    def _rebuild_index(self):
         
        new_index = faiss.IndexFlatL2(384)

        new_records = {}

        next_id = 0

        for record in self.vector_records.values():

           new_index.add(
            np.array(
                [record.chunk.embedding],
                dtype="float32",
            )
        )
 
           record.vector_id = next_id

           new_records[next_id] = record

           next_id += 1
        self.index = new_index
        self.vector_records = new_records
        self.next_id = next_id
        persistence_service.save_index(self.index)

    
    def _save_metadata(self):    

        metadata = {}

        for vector_id, record in self.vector_records.items():
            metadata[str(vector_id)] = record.to_dict()

        persistence_service.save_metadata(metadata)


    def delete_document(self, document_id: str):
        original_count = len(self.vector_records)  
        
        self.vector_records = {
        vector_id: record
        for vector_id, record in self.vector_records.items()
        if record.document_id != document_id
    }
        deleted_count = original_count - len(self.vector_records)
        if deleted_count == 0:
              logger.warning(
            "No vectors found for document %s",
            document_id,
        ) 
              return 
        self._rebuild_index()

        self._save_metadata()
        logger.info(
        "Deleted %s vectors for document %s",
        deleted_count,
        document_id,
    )