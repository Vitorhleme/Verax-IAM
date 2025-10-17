# app/models/user.py

import uuid
from sqlalchemy import Integer, Column, String, Boolean, ForeignKey, Table
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.db.base_class import Base

# Tabela de junção para o relacionamento muitos-para-muitos entre User e Role
user_roles = Table(
    "user_roles",
    Base.metadata,
    Column("user_id", UUID(as_uuid=True), ForeignKey("users.id"), primary_key=True),
    Column("role_id", Integer, ForeignKey("roles.id"), primary_key=True),
)

class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(100), nullable=False)
    is_active = Column(Boolean(), default=True)
    
    organization_id = Column(UUID(as_uuid=True), ForeignKey("organizations.id"))

    # Relacionamento: Um usuário pertence a uma organização
    organization = relationship("Organization", back_populates="users")
    
    # Relacionamento: Um usuário pode ter muitos papéis
    roles = relationship("Role", secondary=user_roles, backref="users")