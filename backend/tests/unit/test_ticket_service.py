import pytest
from app.schemas.customer import CustomerCreate
from app.schemas.ticket import TicketCreate, TicketStatusUpdate
from app.models.ticket import TicketStatus
from app.core.exceptions import TicketNotFoundError, CustomerNotFoundError


class TestTicketService:
    def test_create_ticket_success(self, ticket_service, customer_service):
        customer_data = CustomerCreate(
            name="Juan Perez",
            email="juan@example.com",
            company="Tech Corp"
        )
        customer = customer_service.create_customer(customer_data)

        ticket_data = TicketCreate(
            customer_id=customer.id,
            title="Error en login",
            description="No puedo iniciar sesion"
        )

        result = ticket_service.create_ticket(ticket_data)

        assert result.id is not None
        assert result.customer_id == customer.id
        assert result.title == "Error en login"
        assert result.description == "No puedo iniciar sesion"
        assert result.status == TicketStatus.PENDING
        assert result.created_at is not None

    def test_create_ticket_customer_not_found_raises_error(self, ticket_service):
        ticket_data = TicketCreate(
            customer_id=9999,
            title="Error en login",
            description="No puedo iniciar sesion"
        )

        with pytest.raises(CustomerNotFoundError):
            ticket_service.create_ticket(ticket_data)

    def test_get_ticket_by_id_success(self, ticket_service, customer_service):
        customer_data = CustomerCreate(
            name="Maria Lopez",
            email="maria@example.com",
            company="Innovatech"
        )
        customer = customer_service.create_customer(customer_data)

        ticket_data = TicketCreate(
            customer_id=customer.id,
            title="Problema con factura",
            description="La factura tiene un error"
        )
        created = ticket_service.create_ticket(ticket_data)

        result = ticket_service.get_ticket_by_id(created.id)

        assert result is not None
        assert result.id == created.id
        assert result.title == "Problema con factura"

    def test_get_ticket_by_id_not_found_raises_error(self, ticket_service):
        with pytest.raises(TicketNotFoundError):
            ticket_service.get_ticket_by_id(9999)

    def test_get_all_tickets_returns_list(self, ticket_service, customer_service):
        customer_data = CustomerCreate(
            name="Carlos Ruiz",
            email="carlos@example.com",
            company="Test Corp"
        )
        customer = customer_service.create_customer(customer_data)

        ticket_data1 = TicketCreate(
            customer_id=customer.id,
            title="Ticket 1",
            description="Descripcion 1"
        )
        ticket_data2 = TicketCreate(
            customer_id=customer.id,
            title="Ticket 2",
            description="Descripcion 2"
        )
        ticket_service.create_ticket(ticket_data1)
        ticket_service.create_ticket(ticket_data2)

        result = ticket_service.get_all_tickets()

        assert isinstance(result, list)
        assert len(result) == 2

    def test_get_tickets_by_customer_success(self, ticket_service, customer_service):
        customer_data = CustomerCreate(
            name="Ana Torres",
            email="ana@example.com",
            company="Customer Corp"
        )
        customer = customer_service.create_customer(customer_data)

        ticket_data1 = TicketCreate(
            customer_id=customer.id,
            title="Ticket Cliente 1",
            description="Descripcion 1"
        )
        ticket_data2 = TicketCreate(
            customer_id=customer.id,
            title="Ticket Cliente 2",
            description="Descripcion 2"
        )
        ticket_service.create_ticket(ticket_data1)
        ticket_service.create_ticket(ticket_data2)

        result = ticket_service.get_tickets_by_customer(customer.id)

        assert isinstance(result, list)
        assert len(result) == 2
        assert all(t.customer_id == customer.id for t in result)

    def test_get_tickets_by_customer_not_found_raises_error(self, ticket_service):
        with pytest.raises(CustomerNotFoundError):
            ticket_service.get_tickets_by_customer(9999)

    def test_update_ticket_status_to_in_progress(self, ticket_service, customer_service):
        customer_data = CustomerCreate(
            name="Pedro Gomez",
            email="pedro@example.com",
            company="Status Corp"
        )
        customer = customer_service.create_customer(customer_data)

        ticket_data = TicketCreate(
            customer_id=customer.id,
            title="Ticket para actualizar",
            description="Actualizando estado"
        )
        created = ticket_service.create_ticket(ticket_data)

        status_update = TicketStatusUpdate(status=TicketStatus.IN_PROGRESS)
        result = ticket_service.update_ticket_status(created.id, status_update)

        assert result is not None
        assert result.status == TicketStatus.IN_PROGRESS

    def test_update_ticket_status_to_finished(self, ticket_service, customer_service):
        customer_data = CustomerCreate(
            name="Laura Martinez",
            email="laura@example.com",
            company="Finish Corp"
        )
        customer = customer_service.create_customer(customer_data)

        ticket_data = TicketCreate(
            customer_id=customer.id,
            title="Ticket para finalizar",
            description="Finalizando ticket"
        )
        created = ticket_service.create_ticket(ticket_data)

        status_update = TicketStatusUpdate(status=TicketStatus.FINISHED)
        result = ticket_service.update_ticket_status(created.id, status_update)

        assert result is not None
        assert result.status == TicketStatus.FINISHED

    def test_update_ticket_status_not_found_raises_error(self, ticket_service):
        status_update = TicketStatusUpdate(status=TicketStatus.IN_PROGRESS)

        with pytest.raises(TicketNotFoundError):
            ticket_service.update_ticket_status(9999, status_update)
