# app/schemas/organization.py

import uuid
from pydantic import BaseModel

class OrganizationBase(BaseModel):
    name: str

class OrganizationCreate(OrganizationBase):
    pass

class OrganizationRead(OrganizationBase):
    id: uuid.UUID
    
    class Config:
        orm_mode = True