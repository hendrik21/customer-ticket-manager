from fastapi import Depends
from sqlalchemy.orm import Session
from pymongo.database import Database
from app.database.database import SessionLocal
from app.database.mongo import get_mongo_db
from app.repositories.customer_repository import CustomerRepository
from app.repositories.ticket_repository import TicketRepository
from app.repositories.audit_repository import AuditRepository
from app.services.customer_service import CustomerService
from app.services.ticket_service import TicketService
from app.services.audit_service import AuditService


def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_mongo() -> Database:
    return get_mongo_db()


def get_customer_service(db: Session = Depends(get_db)) -> CustomerService:
    customer_repository = CustomerRepository(db)
    return CustomerService(customer_repository)


def get_ticket_service(db: Session = Depends(get_db)) -> TicketService:
    customer_repository = CustomerRepository(db)
    ticket_repository = TicketRepository(db)
    return TicketService(ticket_repository, customer_repository)


def get_audit_service(mongo: Database = Depends(get_mongo)) -> AuditService:
    audit_repository = AuditRepository(mongo)
    return AuditService(audit_repository)
