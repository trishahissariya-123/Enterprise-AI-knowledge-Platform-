import logging
from app.document.models import DocumentChunk
from app.core.config import settings

logger=logging.getLogger(__name__)

class DocumentChunker:
    """
    Splits document text into overlapping chunks.
    """
    def __init__(self):
        self.chunk_size=settings.DOCUMENT_CHUNK_SIZE
        self.chunk_overlap=settings.DOCUMENT_CHUNK_OVERLAP

    def split(self, text:str,  filename: str, document_id: str)->list[DocumentChunk]:

         chunks:list[DocumentChunk]=[]
         start=0
         chunk_id=1
         while start< len(text):
             end=min(start+self.chunk_size,len(text))
             chunk_text=text[start:end]

             chunk = DocumentChunk(
            chunk_id=chunk_id,
            text=chunk_text,
            start_index=start,
            end_index=end,
            character_count=len(chunk_text),
            filename=filename,
        )
             chunks.append(chunk)
             logger.info(
            "Chunk %s filename=%s",
            chunk.chunk_id,
            chunk.filename,
        )
           
             chunk_id+=1
             if end==len(text):
                break
             start=end-self.chunk_overlap

         logger.info("Created %s chunks", len(chunks))
         return chunks