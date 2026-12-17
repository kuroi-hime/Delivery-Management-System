# config.py : centraliser les paramètres de l'application
# lru_cache : permet de conserver la première instance de Settings
# et de la réutiliser lors des appels suivants.
from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # Application
    app_name: str = ""
    app_version: str = ""
    debug: bool = False
    environement: str = ""

    # Database
    database_host: str = ""
    database_port: int = 0
    database_user: str = ""
    database_password: str = ""
    database_driver: str = ""
    database_name: str = ""

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=False,
    )

@lru_cache
def get_settings() -> Settings:
    return Settings()