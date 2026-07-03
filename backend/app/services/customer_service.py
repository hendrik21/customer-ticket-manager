from typing import List, Optional
from app.models.customer import Customer
from app.schemas.customer import CustomerCreate, CustomerUpdate, CustomerResponse
from app.repositories.interfaces.customer_repository_interface import CustomerRepositoryInterface
from app.services.interfaces.customer_service_interface import CustomerServiceInterface
from app.core.exceptions import CustomerNotFoundError, CustomerAlreadyExistsError


class CustomerService(CustomerServiceInterface):
    def __init__(self, customer_repository: CustomerRepositoryInterface):
        self._customer_repository = customer_repository

    def get_all_customers(self) -> List[CustomerResponse]:
        customers = self._customer_repository.get_all()
        return [CustomerResponse.model_validate(c) for c in customers]

    def get_customer_by_id(self, customer_id: int) -> Optional[CustomerResponse]:
        customer = self._customer_repository.get_by_id(customer_id)
        if not customer:
            raise CustomerNotFoundError(customer_id)
        return CustomerResponse.model_validate(customer)

    def create_customer(self, customer_data: CustomerCreate) -> CustomerResponse:
        existing = self._customer_repository.get_by_email(customer_data.email)
        if existing:
            raise CustomerAlreadyExistsError(customer_data.email)

        customer = Customer(
            name=customer_data.name,
            email=customer_data.email,
            company=customer_data.company,
        )
        created = self._customer_repository.create(customer)
        return CustomerResponse.model_validate(created)

    def update_customer(self, customer_id: int, customer_data: CustomerUpdate) -> Optional[CustomerResponse]:
        customer = self._customer_repository.get_by_id(customer_id)
        if not customer:
            raise CustomerNotFoundError(customer_id)

        if customer_data.email and customer_data.email != customer.email:
            existing = self._customer_repository.get_by_email(customer_data.email)
            if existing:
                raise CustomerAlreadyExistsError(customer_data.email)

        update_data = customer_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(customer, key, value)

        updated = self._customer_repository.update(customer)
        return CustomerResponse.model_validate(updated)

    def delete_customer(self, customer_id: int) -> bool:
        customer = self._customer_repository.get_by_id(customer_id)
        if not customer:
            raise CustomerNotFoundError(customer_id)
        self._customer_repository.delete(customer)
        return True
