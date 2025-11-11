from pydantic_settings import BaseSettings
from pathlib import Path
from typing import Any
import re

BASE_DIR = Path(__file__).resolve().parent.parent.parent

class Settings(BaseSettings):
    TELEGRAM_BOT_TOKEN: str
    YANDEX_API_KEY: str
    YANDEX_API_KEY_ID: str
    YANDEX_API_MODEL_URI: str
    YANDEX_API_URL: str
    YANDEX_CLOUD_CATALOG_ID: str

    class Config:
        env_file = BASE_DIR / '.env'

    def get_telegram_bot_token(self) -> str:
        return self.TELEGRAM_BOT_TOKEN
    
    def get_yandex_api_key(self) -> str:
        return self.YANDEX_API_KEY
    
    def get_yandex_api_key_id(self) -> str:
        return self.YANDEX_API_KEY_ID
    
    def get_yandex_api_model_uri(self) -> str:
        return self.YANDEX_API_MODEL_URI
    
    def get_yandex_api_url(self) -> str:
        return self.YANDEX_API_URL
    
    def get_yandex_cloud_catalog_id(self) -> str:
        return self.YANDEX_CLOUD_CATALOG_ID
    
settings = Settings()
