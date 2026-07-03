import pytest
from app.schemas.customer import CustomerCreate, CustomerUpdate
from app.core.exceptions import CustomerNotFoundError, CustomerAlreadyExistsError


class TestCustomerService:
    def test_create_customer_success(self, customer_service):
        customer_data = CustomerCreate(
            name="Juan Perez",
            email="juan@example.com",
            company="Tech Corp"
        )

        result = customer_service.create_customer(customer_data)

        assert result.id is not None
        assert result.name == "Juan Perez"
        assert result.email == "juan@example.com"
        assert result.company == "Tech Corp"
        assert result.created_at is not None

    def test_create_customer_duplicate_email_raises_error(self, customer_service):
        customer_data = CustomerCreate(
            name="Juan Perez",
            email="juan@example.com",
            company="Tech Corp"
        )
        customer_service.create_customer(customer_data)

        duplicate_data = CustomerCreate(
            name="Otro Juan",
            email="juan@example.com",
            company="Otra Empresa"
        )

        with pytest.raises(CustomerAlreadyExistsError):
            customer_service.create_customer(duplicate_data)

    def test_get_customer_by_id_success(self, customer_service):
        customer_data = CustomerCreate(
            name="Maria Lopez",
            email="maria@example.com",
            company="Innovatech"
        )
        created = customer_service.create_customer(customer_data)

        result = customer_service.get_customer_by_id(created.id)

        assert result is not None
        assert result.id == created.id
        assert result.name == "Maria Lopez"
        assert result.email == "maria@example.com"

    def test_get_customer_by_id_not_found_raises_error(self, customer_service):
        with pytest.raises(CustomerNotFoundError):
            customer_service.get_customer_by_id(9999)

    def test_get_all_customers_returns_list(self, customer_service):
        customer_data1 = CustomerCreate(
            name="Cliente 1",
            email="cliente1@example.com",
            company="Empresa 1"
        )
        customer_data2 = CustomerCreate(
            name="Cliente 2",
            email="cliente2@example.com",
            company="Empresa 2"
        )
        customer_service.create_customer(customer_data1)
        customer_service.create_customer(customer_data2)

        result = customer_service.get_all_customers()

        assert isinstance(result, list)
        assert len(result) == 2

    def test_update_customer_success(self, customer_service):
        customer_data = CustomerCreate(
            name="Carlos Ruiz",
            email="carlos@example.com",
            company="Old Corp"
        )
        created = customer_service.create_customer(customer_data)

        update_data = CustomerUpdate(name="Carlos Ruiz Updated", company="New Corp")
        result = customer_service.update_customer(created.id, update_data)

        assert result is not None
        assert result.name == "Carlos Ruiz Updated"
        assert result.company == "New Corp"
        assert result.email == "carlos@example.com"

    def test_update_customer_not_found_raises_error(self, customer_service):
        update_data = CustomerUpdate(name="Updated Name")

        with pytest.raises(CustomerNotFoundError):
            customer_service.update_customer(9999, update_data)

    def test_delete_customer_success(self, customer_service):
        customer_data = CustomerCreate(
            name="Ana Torres",
            email="ana@example.com",
            company="Delete Corp"
        )
        created = customer_service.create_customer(customer_data)

        result = customer_service.delete_customer(created.id)

        assert result is True

        with pytest.raises(CustomerNotFoundError):
            customer_service.get_customer_by_id(created.id)

    def test_delete_customer_not_found_raises_error(self, customer_service):
        with pytest.raises(CustomerNotFoundError):
            customer_service.delete_customer(9999)
