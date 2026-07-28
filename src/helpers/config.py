from pydantic_settings import BaseSettings, SettingsConfigDict
from src.moedels import ResponseSignal
class Settings(BaseSettings):
    App_NAME: str = ""
    APP_VERSION: str = ""
    OPENAI_API_KEY: str = ""
    FILE_AllOWED_TYPES: list[str] = []
    FILE_MAX_SIZE: int =0
    FILE_DEFAULT_CHUNCK_SIZE: int =512000
    MONGO_URL: str = ""
    MONGO_DATABASE: str = ""

    model_config = SettingsConfigDict(
        env_file="src/.env"
    )

def get_settings():
    return Settings()