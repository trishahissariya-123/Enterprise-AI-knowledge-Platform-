import logging
import fitz
from fastapi import UploadFile, HTTPException
logger=logging.getLogger(__name__)

class DocumentParser:
    SUPPORTED_TYPES={"application/pdf"}

    async def extract_text(self, file: UploadFile)-> str:
        if file.content_type not in self.SUPPORTED_TYPES:
            raise HTTPException (status_code =400,
                                 detail="Only PDF files are supported")

        logger.info("extracting text from %s", file.filename)
        pdf_bytes= await file.read()
        document=fitz.open(stream=pdf_bytes, filetype="pdf")
        texts=[]

        for page in document:
            texts.append(page.get_text())
        text="".join(texts)    

        document.close()
        logger.info(" Extracted %s characters from %s", len(text), file.filename)   
        return text 