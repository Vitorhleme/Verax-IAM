# app/core/security.py

import bcrypt
from datetime import datetime, timedelta
from typing import Any
from jose import jwt

from app.core.config import settings

ALGORITHM = settings.ALGORITHM

def create_access_token(subject: str | Any, expires_delta: timedelta | None = None) -> str:
    """Cria um novo token de acesso JWT."""
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(
            minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
        )
    to_encode = {"exp": expire, "sub": str(subject)}
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verifica a senha em texto puro contra o hash."""
    # A biblioteca bcrypt lida com a codificação para bytes automaticamente
    return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))

def get_password_hash(password: str) -> str:
    """Gera o hash de uma senha."""
    # A biblioteca bcrypt lida com a codificação para bytes automaticamente
    # e retorna o hash como uma string decodificada.
    hashed_bytes = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    return hashed_bytes.decode('utf-8')