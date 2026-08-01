from dataclasses import dataclass

@dataclass
class SourceCitation:
    filename:str | None
    chunk_id:int
    page_number: int | None
