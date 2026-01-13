# app/settings.py
from pydantic import BaseSettings


class Settings(BaseSettings):
    ENV: str = "local"

    SERVICE_BUS_CONNECTION_STRING: str = ""
    SERVICE_BUS_QUEUE_NAME: str = "intrusion-events"

    BLOB_CONNECTION_STRING: str = ""
    BLOB_CONTAINER_NAME: str = "raw-events"

    class Config:
        env_file = ".env"


settings = Settings()
