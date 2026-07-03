from typing import List, Optional
from app.models.ticket import Ticket
from app.schemas.ticket import TicketCreate, TicketStatusUpdate, TicketResponse
from app.repositories.interfaces.customer_repository_interface import CustomerRepositoryInterface
from app.repositories.interfaces.ticket_repository_interface import TicketRepositoryInterface
from app.services.interfaces.ticket_service_interface import TicketServiceInterface
from app.core.exceptions import TicketNotFoundError, CustomerNotFoundError


class TicketService(TicketServiceInterface):
    def __init__(
        self,
        ticket_repository: TicketRepositoryInterface,
        customer_repository: CustomerRepositoryInterface,
    ):
        self._ticket_repository = ticket_repository
        self._customer_repository = customer_repository

    def get_all_tickets(self) -> List[TicketResponse]:
        tickets = self._ticket_repository.get_all()
        return [TicketResponse.model_validate(t) for t in tickets]

    def get_ticket_by_id(self, ticket_id: int) -> Optional[TicketResponse]:
        ticket = self._ticket_repository.get_by_id(ticket_id)
        if not ticket:
            raise TicketNotFoundError(ticket_id)
        return TicketResponse.model_validate(ticket)

    def get_tickets_by_customer(self, customer_id: int) -> List[TicketResponse]:
        customer = self._customer_repository.get_by_id(customer_id)
        if not customer:
            raise CustomerNotFoundError(customer_id)
        tickets = self._ticket_repository.get_by_customer_id(customer_id)
        return [TicketResponse.model_validate(t) for t in tickets]

    def create_ticket(self, ticket_data: TicketCreate) -> TicketResponse:
        customer = self._customer_repository.get_by_id(ticket_data.customer_id)
        if not customer:
            raise CustomerNotFoundError(ticket_data.customer_id)

        ticket = Ticket(
            customer_id=ticket_data.customer_id,
            title=ticket_data.title,
            description=ticket_data.description,
        )
        created = self._ticket_repository.create(ticket)
        return TicketResponse.model_validate(created)

    def update_ticket_status(self, ticket_id: int, status_data: TicketStatusUpdate) -> Optional[TicketResponse]:
        ticket = self._ticket_repository.get_by_id(ticket_id)
        if not ticket:
            raise TicketNotFoundError(ticket_id)

        ticket.status = status_data.status
        updated = self._ticket_repository.update(ticket)
        return TicketResponse.model_validate(updated)
