# app/api/v1/endpoints/auth.py

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app import crud, schemas
from app.api import deps
from app.core.security import create_access_token, verify_password

router = APIRouter()

def _create_initial_roles(db: Session):
    """Cria os papéis iniciais se eles não existirem."""
    roles = ["Admin", "Gestor", "Motorista"]
    for role_name in roles:
        role = crud.role.get_by_name(db, name=role_name)
        if not role:
            crud.role.create(db, obj_in=schemas.RoleCreate(name=role_name, description=f"Papel de {role_name}"))

@router.post("/register", status_code=status.HTTP_201_CREATED)
def register_new_user(
    *,
    db: Session = Depends(deps.get_db),
    user_in: schemas.UserRegister,
) -> dict:
    """
    Cria uma nova organização e seu primeiro usuário administrador.
    """
    # Garante que os papéis existam no banco
    _create_initial_roles(db)

    org = crud.organization.get_by_name(db, name=user_in.organization_name)
    if org:
        raise HTTPException(
            status_code=400,
            detail="Uma organização com este nome já existe.",
        )
    user = crud.user.get_by_email(db, email=user_in.email)
    if user:
        raise HTTPException(
            status_code=400,
            detail="Um usuário com este e-mail já existe.",
        )

    organization_obj = crud.organization.create(
        db, obj_in=schemas.OrganizationCreate(name=user_in.organization_name)
    )
    
    user_obj = crud.user.create(
        db, obj_in=schemas.UserCreate(
            email=user_in.email, 
            password=user_in.password, 
            full_name=user_in.full_name
        )
    )
    
    user_obj.organization_id = organization_obj.id
    
    # --- CORREÇÃO APLICADA AQUI ---
    # Atribui o papel de Admin ao novo usuário
    admin_role = crud.role.get_by_name(db, name="Admin")
    if admin_role:
        user_obj.roles.append(admin_role)
    # -----------------------------

    db.add(user_obj)
    db.commit()

    return {"message": "Organização e usuário administrador criados com sucesso."}


@router.post("/token", response_model=schemas.Token)
def login_for_access_token(
    db: Session = Depends(deps.get_db),
    form_data: OAuth2PasswordRequestForm = Depends(),
):
    """
    Autentica o usuário e retorna um token de acesso.
    """
    user = crud.user.get_by_email(db, email=form_data.username)
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="E-mail ou senha incorretos",
            headers={"WWW-Authenticate": "Bearer"},
        )
    if not user.is_active:
        raise HTTPException(status_code=400, detail="Usuário inativo")

    access_token = create_access_token(subject=user.id)
    return {
        "access_token": access_token,
        "token_type": "bearer",
    }