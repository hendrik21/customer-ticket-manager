from abc import ABC, abstractmethod
from typing import List, Optional
from app.models.customer import Customer


class CustomerRepositoryInterface(ABC):
    @abstractmethod
    def get_all(self) -> List[Customer]:
        raise NotImplementedError

    @abstractmethod
    def get_by_id(self, customer_id: int) -> Optional[Customer]:
        raise NotImplementedError

    @abstractmethod
    def get_by_email(self, email: str) -> Optional[Customer]:
        raise NotImplementedError

    @abstractmethod
    def create(self, customer: Customer) -> Customer:
        raise NotImplementedError

    @abstractmethod
    def update(self, customer: Customer) -> Customer:
        raise NotImplementedError

    @abstractmethod
    def delete(self, customer: Customer) -> None:
        raise NotImplementedError
