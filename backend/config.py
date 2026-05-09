# config.py
from pydantic import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql+asyncpg://user:password@localhost:5432/farm_db"
    MQTT_BROKER_URL: str = "mqtt://localhost:1883"
    MODBUS_HOST: str = "127.0.0.1"
    MODBUS_PORT: int = 502
    IRRIGATION_THRESHOLD: float = 30.0  # soil moisture percentage

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
