from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.ticket import Ticket
from app.repositories.interfaces.ticket_repository_interface import TicketRepositoryInterface


class TicketRepository(TicketRepositoryInterface):
    def __init__(self, db: Session):
        self._db = db

    def get_all(self) -> List[Ticket]:
        return self._db.query(Ticket).order_by(Ticket.created_at.desc()).all()

    def get_by_id(self, ticket_id: int) -> Optional[Ticket]:
        return self._db.query(Ticket).filter(Ticket.id == ticket_id).first()

    def get_by_customer_id(self, customer_id: int) -> List[Ticket]:
        return (
            self._db.query(Ticket)
            .filter(Ticket.customer_id == customer_id)
            .order_by(Ticket.created_at.desc())
            .all()
        )

    def create(self, ticket: Ticket) -> Ticket:
        self._db.add(ticket)
        self._db.commit()
        self._db.refresh(ticket)
        return ticket

    def update(self, ticket: Ticket) -> Ticket:
        self._db.merge(ticket)
        self._db.commit()
        self._db.refresh(ticket)
        return ticket
