from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.core.dependencies import get_db
from app.core.exceptions import TicketNotFoundError, CustomerNotFoundError
from app.repositories.customer_repository import CustomerRepository
from app.repositories.ticket_repository import TicketRepository
from app.services.ticket_service import TicketService
from app.schemas.ticket import TicketCreate, TicketStatusUpdate, TicketResponse

router = APIRouter(prefix="/tickets", tags=["tickets"])


def get_ticket_service(db: Session = Depends(get_db)) -> TicketService:
    customer_repository = CustomerRepository(db)
    ticket_repository = TicketRepository(db)
    return TicketService(ticket_repository, customer_repository)


@router.get("/", response_model=List[TicketResponse], status_code=status.HTTP_200_OK)
def list_tickets(service: TicketService = Depends(get_ticket_service)):
    return service.get_all_tickets()


@router.get("/{ticket_id}", response_model=TicketResponse, status_code=status.HTTP_200_OK)
def get_ticket(ticket_id: int, service: TicketService = Depends(get_ticket_service)):
    try:
        return service.get_ticket_by_id(ticket_id)
    except TicketNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Ticket with id {ticket_id} not found",
        )


@router.get("/customer/{customer_id}", response_model=List[TicketResponse], status_code=status.HTTP_200_OK)
def list_tickets_by_customer(customer_id: int, service: TicketService = Depends(get_ticket_service)):
    try:
        return service.get_tickets_by_customer(customer_id)
    except CustomerNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Customer with id {customer_id} not found",
        )


@router.post("/", response_model=TicketResponse, status_code=status.HTTP_201_CREATED)
def create_ticket(ticket_data: TicketCreate, service: TicketService = Depends(get_ticket_service)):
    try:
        return service.create_ticket(ticket_data)
    except CustomerNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Customer with id {ticket_data.customer_id} not found",
        )


@router.patch("/{ticket_id}/status", response_model=TicketResponse, status_code=status.HTTP_200_OK)
def update_ticket_status(
    ticket_id: int,
    status_data: TicketStatusUpdate,
    service: TicketService = Depends(get_ticket_service),
):
    try:
        return service.update_ticket_status(ticket_id, status_data)
    except TicketNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Ticket with id {ticket_id} not found",
        )
