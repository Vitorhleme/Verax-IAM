# app/db/session.py

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# IMPORTANTE: Mova isso para variáveis de ambiente em um projeto real
# Exemplo: postgresql://[user]:[password]@[host]:[port]/[dbname]
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:Admin123@localhost:5432/verax"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    # A opção connect_args só é necessária para SQLite. Removida para PostgreSQL.
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    """
    Função para obter uma sessão do banco de dados para cada requisição.
    Garante que a sessão seja sempre fechada após o uso.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()