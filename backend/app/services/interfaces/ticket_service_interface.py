from abc import ABC, abstractmethod
from typing import List, Optional
from app.schemas.ticket import TicketCreate, TicketStatusUpdate, TicketResponse
from app.models.ticket import TicketStatus


class TicketServiceInterface(ABC):
    @abstractmethod
    def get_all_tickets(self) -> List[TicketResponse]:
        raise NotImplementedError

    @abstractmethod
    def get_ticket_by_id(self, ticket_id: int) -> Optional[TicketResponse]:
        raise NotImplementedError

    @abstractmethod
    def get_tickets_by_customer(self, customer_id: int) -> List[TicketResponse]:
        raise NotImplementedError

    @abstractmethod
    def create_ticket(self, ticket_data: TicketCreate) -> TicketResponse:
        raise NotImplementedError

    @abstractmethod
    def update_ticket_status(self, ticket_id: int, status_data: TicketStatusUpdate) -> Optional[TicketResponse]:
        raise NotImplementedError
