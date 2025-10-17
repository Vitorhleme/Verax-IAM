# app/core/config.py

# A importação mudou de 'pydantic' para 'pydantic_settings'
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # IMPORTANTE: Em um ambiente de produção, estes valores devem vir
    # de um arquivo .env ou das variáveis de ambiente do sistema.
    SECRET_KEY: str = "uma-chave-secreta-muito-forte-e-dificil-de-adivinhar"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8 # 8 dias

    class Config:
        case_sensitive = True

settings = Settings()