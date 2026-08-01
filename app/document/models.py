from dataclasses import dataclass, field

@dataclass
class DocumentChunk:
     """Represents a single chunk of a document"""
     chunk_id: int
     text: str
     start_index: int
     end_index: int
     character_count: int

     # Document metadata
     filename: str | None = None
     page_number: int | None = None
     document_id: str | None = None

     embedding: list[float] | None = field(default=None)