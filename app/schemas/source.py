from pydantic import BaseModel

class SourceResponse(BaseModel):
       filename:str | None = None
       chunk_id: int
       page_number:int | None = None