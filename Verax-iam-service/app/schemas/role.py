# app/schemas/role.py

from pydantic import BaseModel

# Schema base com os campos comuns
class RoleBase(BaseModel):
    name: str
    description: str | None = None

# Schema para criação (pode ser o mesmo que o base neste caso)
class RoleCreate(RoleBase):
    pass

# Schema para leitura, que inclui o ID vindo do banco
class RoleRead(RoleBase):
    id: int

    class Config:
        # Ajuda o Pydantic a converter dados do SQLAlchemy para o schema
        orm_mode = True