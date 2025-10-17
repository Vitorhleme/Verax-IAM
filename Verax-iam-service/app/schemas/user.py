# app/schemas/user.py

import uuid
from pydantic import BaseModel, EmailStr
from typing import List

from .organization import OrganizationRead
from .role import RoleRead

# Propriedades base compartilhadas por todos os schemas de usuário
class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    is_active: bool = True

# Schema para criação de um novo usuário. Requer a senha.
class UserCreate(UserBase):
    password: str

# Schema para atualizar um usuário. Todos os campos são opcionais.
class UserUpdate(BaseModel):
    email: EmailStr | None = None
    full_name: str | None = None
    password: str | None = None
    is_active: bool | None = None

# Schema principal para leitura/retorno de um usuário da API.
# NUNCA inclua a senha aqui.
# Ele inclui os dados da organização e os papéis do usuário.
class UserRead(UserBase):
    id: uuid.UUID
    organization: OrganizationRead  # Aninhando o schema da organização
    roles: List[RoleRead] = []      # Aninhando uma lista de schemas de papéis

    class Config:
        orm_mode = True

# Schema para o processo de registro inicial
class UserRegister(BaseModel):
    organization_name: str
    full_name: str
    email: EmailStr
    password: str