from abc import ABC, abstractmethod
from typing import List, Optional
from app.schemas.audit import AuditLogCreate, AuditLogResponse


class AuditRepositoryInterface(ABC):
    @abstractmethod
    def create(self, audit_log: AuditLogCreate) -> AuditLogResponse:
        raise NotImplementedError

    @abstractmethod
    def get_all(self) -> List[AuditLogResponse]:
        raise NotImplementedError

    @abstractmethod
    def get_by_ticket_id(self, ticket_id: int) -> List[AuditLogResponse]:
        raise NotImplementedError

    @abstractmethod
    def get_by_user(self, user: str) -> List[AuditLogResponse]:
        raise NotImplementedError

    @abstractmethod
    def get_by_action(self, action: str) -> List[AuditLogResponse]:
        raise NotImplementedError
