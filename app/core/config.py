from pydantic_settings import BaseSettings, SettingsConfigDict
class Settings(BaseSettings):
    APP_NAME:str
    APP_VERSION: str
    HOST: str
    PORT: int
    DEBUG: bool
    DATABASE_URL: str
    REDIS_HOST: str
    REDIS_PORT: int
    REDIS_PASSWORD: str=""
    REDIS_DB:int
    GROQ_API_KEY: str
    GROQ_MODEL: str
    HF_MODEL:str
    HUGGINGFACE_API_KEY:str
    DOCUMENT_CHUNK_SIZE: int = 1000
    DOCUMENT_CHUNK_OVERLAP: int = 200
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
    EMBEDDING_BATCH_SIZE: int = 64
    model_config=SettingsConfigDict(
         env_file="backend/.env"
    )
settings=Settings()         
