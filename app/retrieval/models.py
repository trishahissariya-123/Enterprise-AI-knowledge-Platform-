from dataclasses import dataclass

from app.vectorstore.models import VectorRecord


@dataclass
class RetrievalResult:
    record: VectorRecord
    distance: float