from abc import ABC, abstractmethod
from typing import List, Optional
from app.schemas.customer import CustomerCreate, CustomerUpdate, CustomerResponse


class CustomerServiceInterface(ABC):
    @abstractmethod
    def get_all_customers(self) -> List[CustomerResponse]:
        raise NotImplementedError

    @abstractmethod
    def get_customer_by_id(self, customer_id: int) -> Optional[CustomerResponse]:
        raise NotImplementedError

    @abstractmethod
    def create_customer(self, customer_data: CustomerCreate) -> CustomerResponse:
        raise NotImplementedError

    @abstractmethod
    def update_customer(self, customer_id: int, customer_data: CustomerUpdate) -> Optional[CustomerResponse]:
        raise NotImplementedError

    @abstractmethod
    def delete_customer(self, customer_id: int) -> bool:
        raise NotImplementedError
