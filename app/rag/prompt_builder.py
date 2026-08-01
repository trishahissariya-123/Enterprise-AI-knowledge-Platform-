import logging
from app.retrieval.models import RetrievalResult
logger=logging.getLogger(__name__)

class PromptBuilder:
    def build(self, question:str, results: list[RetrievalResult]) -> str:
        context= "\n\n".join(result.record.chunk.text for result in results)
        prompt = f"""
You are an enterprise AI assistant.

Answer ONLY using the context below.

If the answer cannot be found in the context,
say:

"I couldn't find that information in the uploaded documents."

--------------------------
Context
--------------------------

{context}
--------------------------
Question
--------------------------

{question}

--------------------------
Answer
--------------------------
"""
        return prompt


prompt_builder=PromptBuilder()