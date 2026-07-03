from abc import ABC, abstractmethod
from typing import List, Optional
from app.models.ticket import Ticket


class TicketRepositoryInterface(ABC):
    @abstractmethod
    def get_all(self) -> List[Ticket]:
        raise NotImplementedError

    @abstractmethod
    def get_by_id(self, ticket_id: int) -> Optional[Ticket]:
        raise NotImplementedError

    @abstractmethod
    def get_by_customer_id(self, customer_id: int) -> List[Ticket]:
        raise NotImplementedError

    @abstractmethod
    def create(self, ticket: Ticket) -> Ticket:
        raise NotImplementedError

    @abstractmethod
    def update(self, ticket: Ticket) -> Ticket:
        raise NotImplementedError
