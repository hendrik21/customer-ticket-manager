from pydantic import BaseModel, EmailStr, ConfigDict
from datetime import datetime
from typing import Optional


class CustomerBase(BaseModel):
    name: str
    email: EmailStr
    company: str


class CustomerCreate(CustomerBase):
    pass


class CustomerUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    company: Optional[str] = None


class CustomerResponse(CustomerBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
