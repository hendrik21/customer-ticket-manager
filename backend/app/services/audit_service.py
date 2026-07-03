from typing import List, Optional
from datetime import datetime, timezone
from app.schemas.audit import AuditLogCreate, AuditLogResponse
from app.repositories.interfaces.audit_repository_interface import AuditRepositoryInterface
from app.services.interfaces.audit_service_interface import AuditServiceInterface


class AuditService(AuditServiceInterface):
    def __init__(self, audit_repository: AuditRepositoryInterface):
        self._audit_repository = audit_repository

    def log_action(
        self,
        user: str,
        action: str,
        ticket_id: Optional[int] = None,
        details: Optional[str] = None,
    ) -> AuditLogResponse:
        audit_log = AuditLogCreate(
            user=user,
            action=action,
            ticket_id=ticket_id,
            details=details,
            timestamp=datetime.now(timezone.utc),
        )
        return self._audit_repository.create(audit_log)

    def get_all_logs(self) -> List[AuditLogResponse]:
        return self._audit_repository.get_all()

    def get_logs_by_ticket(self, ticket_id: int) -> List[AuditLogResponse]:
        return self._audit_repository.get_by_ticket_id(ticket_id)

    def get_logs_by_user(self, user: str) -> List[AuditLogResponse]:
        return self._audit_repository.get_by_user(user)

    def get_logs_by_action(self, action: str) -> List[AuditLogResponse]:
        return self._audit_repository.get_by_action(action)
