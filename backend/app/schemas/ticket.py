from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional
from app.models.ticket import TicketStatus


class TicketBase(BaseModel):
    customer_id: int
    title: str
    description: Optional[str] = None


class TicketCreate(TicketBase):
    pass


class TicketStatusUpdate(BaseModel):
    status: TicketStatus


class TicketResponse(TicketBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    status: TicketStatus
    created_at: datetime
