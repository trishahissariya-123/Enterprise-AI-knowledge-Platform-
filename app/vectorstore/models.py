from dataclasses import asdict, dataclass
from app.document.models import DocumentChunk

@dataclass
class VectorRecord:
     vector_id: int
     chunk: DocumentChunk
     filename: str | None = None
     page_number : int | None= None
     document_id : str | None= None

     def to_dict(self):
          return asdict(self)
     
     @staticmethod
     def from_dict(data):
          chunk = DocumentChunk(**data["chunk"])
          return VectorRecord(
               vector_id=data["vector_id"],
            chunk=chunk,
            filename=data.get("filename"),
            page_number=data.get("page_number"),
            document_id=data.get("document_id"),
          )