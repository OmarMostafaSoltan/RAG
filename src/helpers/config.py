import os
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent

class settings(BaseSettings):
    APP_NAME: str
    APP_VERSION: str
    FILE_ALLOWED_TYPES: list
    FILE_MAX_SIZE: int
    FILE_DEFAULT_CHUNK_SIZE : int

# الطريقة الحديثة والوحيدة الصحيحة لتعريف إعدادات الـ .env في Pydantic v2
    model_config = SettingsConfigDict(
        env_file=str(BASE_DIR / ".env"),
        env_file_encoding="utf-8",
        extra="ignore" # بتخليه يتجاهل أي متغيرات تانية في الملف وميضربش خطأ
    )
    
def get_settings():
    return settings()