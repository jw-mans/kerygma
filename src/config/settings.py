from pydantic_settings import BaseSettings
from pathlib import Path
from typing import Any
import re

BASE_DIR = Path(__file__).resolve().parent.parent.parent

class Settings(BaseSettings):
    __TELEGRAM_BOT_TOKEN: str
    __YANDEX_API_KEY: str
    __YANDEX_API_KEY_ID: str
    __YANDEX_API_MODEL_URI: str
    __YANDEX_API_URL: str
    __YANDEX_CLOUD_CATALOG_ID: str

    class Config:
        env_file = BASE_DIR / '.env'

    def __getattr__(self, name: str) -> Any:
        if name.startswith('get_'):
            field_name=f"__{name[4:].upper()}"
            if hasattr(self, field_name):
                return getattr(self, field_name)
        raise AttributeError(f"{self.__class__.__name__} has no attribute {name}")
    
settings = Settings()
