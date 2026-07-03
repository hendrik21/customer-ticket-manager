from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.customer import Customer
from app.repositories.interfaces.customer_repository_interface import CustomerRepositoryInterface


class CustomerRepository(CustomerRepositoryInterface):
    def __init__(self, db: Session):
        self._db = db

    def get_all(self) -> List[Customer]:
        return self._db.query(Customer).order_by(Customer.created_at.desc()).all()

    def get_by_id(self, customer_id: int) -> Optional[Customer]:
        return self._db.query(Customer).filter(Customer.id == customer_id).first()

    def get_by_email(self, email: str) -> Optional[Customer]:
        return self._db.query(Customer).filter(Customer.email == email).first()

    def create(self, customer: Customer) -> Customer:
        self._db.add(customer)
        self._db.commit()
        self._db.refresh(customer)
        return customer

    def update(self, customer: Customer) -> Customer:
        self._db.merge(customer)
        self._db.commit()
        self._db.refresh(customer)
        return customer

    def delete(self, customer: Customer) -> None:
        self._db.delete(customer)
        self._db.commit()
