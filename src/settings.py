from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict()

    db_url: str
    consumer_db_url: str
    broker_url: str = "0.0.0.0:29092"
    topic: str = "test-topic"


settings: Settings = Settings()
