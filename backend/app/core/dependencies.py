from sqlalchemy.orm import Session
from app.database.database import SessionLocal
from app.repositories.customer_repository import CustomerRepository
from app.repositories.ticket_repository import TicketRepository
from app.services.customer_service import CustomerService
from app.services.ticket_service import TicketService


def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_customer_service(db: Session = next(get_db())) -> CustomerService:
    customer_repository = CustomerRepository(db)
    return CustomerService(customer_repository)


def get_ticket_service(db: Session = next(get_db())) -> TicketService:
    customer_repository = CustomerRepository(db)
    ticket_repository = TicketRepository(db)
    return TicketService(ticket_repository, customer_repository)
