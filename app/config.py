import sys

from pydantic_settings import BaseSettings
from loguru import logger


class Settings(BaseSettings):
    db_host: str
    db_port: int
    db_user: str
    db_pass: str
    db_name: str
    secret_key: str
    algorithm: str
    encoding_key: str
    is_dev: bool
    environment: str
    
    alembic_postgres_init_host: str
    alembic_postgres_init_port: int

    class Config:
        env_file = '.env'
        extra = 'ignore'


settings: Settings = Settings()

logger.add(sys.stdout, format="{time:YYYY-MM-DD at HH:mm:ss} | {level} | {file} | {line} | {message}", serialize=True, level="DEBUG")
