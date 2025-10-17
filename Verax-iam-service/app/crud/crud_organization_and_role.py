# app/crud/crud_organization_and_role.py

from sqlalchemy.orm import Session
from app.crud.base import CRUDBase
from app.models import Organization, Role
from app.schemas import OrganizationCreate, RoleCreate

class CRUDOrganization(CRUDBase[Organization, OrganizationCreate, OrganizationCreate]):
    def get_by_name(self, db: Session, *, name: str) -> Organization | None:
        return db.query(Organization).filter(Organization.name == name).first()

class CRUDRole(CRUDBase[Role, RoleCreate, RoleCreate]):
    def get_by_name(self, db: Session, *, name: str) -> Role | None:
        return db.query(Role).filter(Role.name == name).first()

organization = CRUDOrganization(Organization)
role = CRUDRole(Role)