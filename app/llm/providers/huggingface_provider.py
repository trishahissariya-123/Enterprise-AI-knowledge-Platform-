import logging
from langchain_huggingface import HuggingFaceEndpoint
from langchain_core.messages import HumanMessage, SystemMessage
from app.core.config import settings
from app.llm.providers.base_provider import BaseProvider

logger=logging.getLogger(__name__)

class HuggingFaceProvider(BaseProvider):
     def __init__(self):
          self.client=HuggingFaceEndpoint(huggingfacehub_api_token=settings.HF_API_KEY,
                              repo_id=settings.HF_MODEL,
                              temperature=0.2,
                              max_new_tokens=1024)


     def generate(self, prompt:str, system_prompt: str | None=None)-> str:
          try:
               if system_prompt:
                    final_prompt=f"""{system_prompt}
User:{prompt}
Assistant:
"""    
               else:
                    final_prompt=prompt

               response=self.client.invoke(final_prompt)    
               logger.info("Huggingface response generated successfully")
               return response
          except Exception:
              logger.exception("Huggingface provider failed")
              raise
  

