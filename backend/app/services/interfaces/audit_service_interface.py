from abc import ABC, abstractmethod
from typing import List, Optional
from app.schemas.audit import AuditLogCreate, AuditLogResponse


class AuditServiceInterface(ABC):
    @abstractmethod
    def log_action(
        self,
        user: str,
        action: str,
        ticket_id: Optional[int] = None,
        details: Optional[str] = None,
    ) -> AuditLogResponse:
        raise NotImplementedError

    @abstractmethod
    def get_all_logs(self) -> List[AuditLogResponse]:
        raise NotImplementedError

    @abstractmethod
    def get_logs_by_ticket(self, ticket_id: int) -> List[AuditLogResponse]:
        raise NotImplementedError

    @abstractmethod
    def get_logs_by_user(self, user: str) -> List[AuditLogResponse]:
        raise NotImplementedError

    @abstractmethod
    def get_logs_by_action(self, action: str) -> List[AuditLogResponse]:
        raise NotImplementedError
