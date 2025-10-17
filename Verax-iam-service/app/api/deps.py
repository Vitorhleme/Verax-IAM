# app/api/deps.py

from typing import Generator
from jose import jwt, JWTError
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from pydantic import ValidationError
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.core.config import settings
from app.db.session import SessionLocal

# Esta linha cria um "esquema" que diz ao FastAPI para procurar por um
# token no cabeçalho Authorization como "Bearer <token>"
reusable_oauth2 = OAuth2PasswordBearer(
    tokenUrl=f"/api/v1/auth/token"
)

def get_db() -> Generator:
    """
    Dependência que fornece uma sessão de banco de dados para a requisição.
    """
    try:
        db = SessionLocal()
        yield db
    finally:
        db.close()

def get_current_user(
    db: Session = Depends(get_db), token: str = Depends(reusable_oauth2)
) -> models.User:
    """
    Dependência para obter o usuário atual a partir de um token JWT.
    Esta é a função que irá proteger nossas rotas.
    """
    try:
        payload = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM]
        )
        # O Pydantic valida se o payload do token tem o formato esperado
        token_data = schemas.TokenData(**payload)
    except (JWTError, ValidationError):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Não foi possível validar as credenciais",
        )
    
    # Busca o usuário no banco de dados com base no ID (sub) do token
    user = crud.user.get(db, id=token_data.sub)
    if not user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    
    if not user.is_active:
        raise HTTPException(status_code=400, detail="Usuário inativo")
    
    return user