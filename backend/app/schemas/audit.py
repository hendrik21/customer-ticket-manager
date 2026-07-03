from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional


class AuditLogBase(BaseModel):
    user: str
    action: str
    ticket_id: Optional[int] = None
    details: Optional[str] = None
    timestamp: datetime


class AuditLogCreate(AuditLogBase):
    pass


class AuditLogResponse(AuditLogBase):
    model_config = ConfigDict(from_attributes=True)

    id: str
