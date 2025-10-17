# app/crud/crud_user.py

from sqlalchemy.orm import Session

from app.core.security import get_password_hash
from app.crud.base import CRUDBase
from app.models import User
from app.schemas import UserCreate, UserUpdate

class CRUDUser(CRUDBase[User, UserCreate, UserUpdate]):
    def get_by_email(self, db: Session, *, email: str) -> User | None:
        return db.query(User).filter(User.email == email).first()

    def create(self, db: Session, *, obj_in: UserCreate) -> User:
        # Cria um dicionário a partir do schema Pydantic
        create_data = obj_in.dict()
        # Remove a senha em texto puro
        create_data.pop("password")
        # Cria o objeto do modelo SQLAlchemy
        db_obj = User(**create_data)
        # Adiciona o hash da senha ao objeto
        db_obj.hashed_password = get_password_hash(obj_in.password)
        
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    # Você pode adicionar aqui outros métodos, como `authenticate`, `is_admin`, etc.

user = CRUDUser(User)