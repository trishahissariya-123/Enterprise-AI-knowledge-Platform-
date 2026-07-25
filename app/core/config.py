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
    HF_API_KEY:str
    HF_MODEL:str
    model_config=SettingsConfigDict(
         env_file="backend/.env"
    )
settings=Settings()         
