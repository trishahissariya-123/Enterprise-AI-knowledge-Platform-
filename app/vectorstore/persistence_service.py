import json
import logging
from pathlib import Path
import faiss
logger=logging.getLogger(__name__)

class VectorStorePersistenceService:
        BASE_DIR = Path("storage/vectorstore")
        INDEX_FILE = BASE_DIR / "faiss.index"
        METADATA_FILE = BASE_DIR / "metadata.json"

        def __init__(self):
            self.BASE_DIR.mkdir(parents=True, exist_ok=True)

        def   save_index(self, index):
           faiss.write_index(index, str(self.INDEX_FILE))
           logger.info("FAISS index saved")

        def load_index(self):
           if not self.INDEX_FILE.exists():
               return None
           logging.info("Loading FAISS index...")
           return faiss.read_index(str(self.INDEX_FILE))   

        def save_metadata(self, metadata:dict):
           with open(self.METADATA_FILE, "w", encoding="utf-8") as file:
              json.dump(metadata, file, indent=4)
           logger.info("Metadata saved...")
        def load_metadata(self):
           if not self.METADATA_FILE.exists():
               return {}
           with open(self.METADATA_FILE, "r", encoding="utf-8") as file:
              logger.info("Metadata loaded.")
              return json.load(file)

persistence_service = VectorStorePersistenceService()           
             
       