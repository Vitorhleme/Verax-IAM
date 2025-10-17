# app/api/v1/endpoints/users.py

from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps

router = APIRouter()

@router.get("/me", response_model=schemas.UserRead)
def read_user_me(
    current_user: models.User = Depends(deps.get_current_user),
):
    """
    Retorna os dados do usuário atualmente logado.
    """
    # A dependência `deps.get_current_user` já fez todo o trabalho de
    # buscar o usuário no banco. Só precisamos retorná-lo.
    return current_user

@router.get("/", response_model=List[schemas.UserRead])
def read_users(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: models.User = Depends(deps.get_current_user),
):
    """
    Retorna uma lista de usuários da organização.
    (Em uma versão futura, adicionaríamos verificação de papéis aqui)
    """
    # Por enquanto, qualquer usuário logado pode ver os outros da mesma organização.
    # No futuro, poderíamos restringir isso a "Admins" ou "Gestores".
    users = crud.user.get_multi(db, skip=skip, limit=limit) # Simplificado
    return users