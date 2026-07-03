import pytest
from datetime import datetime, timezone
from unittest.mock import MagicMock
from app.schemas.audit import AuditLogCreate, AuditLogResponse
from app.services.audit_service import AuditService


class TestAuditService:
    def test_log_action_success(self):
        mock_repository = MagicMock()
        mock_repository.create.return_value = AuditLogResponse(
            id="507f1f77bcf86cd799439011",
            user="admin",
            action="ticket_status_changed",
            ticket_id=1,
            details="Status changed from pendiente to en_progreso",
            timestamp=datetime.now(timezone.utc),
        )

        service = AuditService(mock_repository)

        result = service.log_action(
            user="admin",
            action="ticket_status_changed",
            ticket_id=1,
            details="Status changed from pendiente to en_progreso",
        )

        assert result.user == "admin"
        assert result.action == "ticket_status_changed"
        assert result.ticket_id == 1
        assert result.details == "Status changed from pendiente to en_progreso"
        mock_repository.create.assert_called_once()

    def test_get_all_logs_success(self):
        mock_repository = MagicMock()
        mock_repository.get_all.return_value = [
            AuditLogResponse(
                id="507f1f77bcf86cd799439011",
                user="admin",
                action="ticket_created",
                ticket_id=1,
                details=None,
                timestamp=datetime.now(timezone.utc),
            ),
            AuditLogResponse(
                id="507f1f77bcf86cd799439012",
                user="user1",
                action="ticket_status_changed",
                ticket_id=1,
                details="Status changed to en_progreso",
                timestamp=datetime.now(timezone.utc),
            ),
        ]

        service = AuditService(mock_repository)

        result = service.get_all_logs()

        assert isinstance(result, list)
        assert len(result) == 2
        mock_repository.get_all.assert_called_once()

    def test_get_logs_by_ticket_success(self):
        mock_repository = MagicMock()
        mock_repository.get_by_ticket_id.return_value = [
            AuditLogResponse(
                id="507f1f77bcf86cd799439011",
                user="admin",
                action="ticket_created",
                ticket_id=1,
                details=None,
                timestamp=datetime.now(timezone.utc),
            ),
        ]

        service = AuditService(mock_repository)

        result = service.get_logs_by_ticket(1)

        assert isinstance(result, list)
        assert len(result) == 1
        assert result[0].ticket_id == 1
        mock_repository.get_by_ticket_id.assert_called_once_with(1)

    def test_get_logs_by_user_success(self):
        mock_repository = MagicMock()
        mock_repository.get_by_user.return_value = [
            AuditLogResponse(
                id="507f1f77bcf86cd799439011",
                user="admin",
                action="ticket_created",
                ticket_id=1,
                details=None,
                timestamp=datetime.now(timezone.utc),
            ),
            AuditLogResponse(
                id="507f1f77bcf86cd799439012",
                user="admin",
                action="ticket_status_changed",
                ticket_id=2,
                details="Status changed to finalizado",
                timestamp=datetime.now(timezone.utc),
            ),
        ]

        service = AuditService(mock_repository)

        result = service.get_logs_by_user("admin")

        assert isinstance(result, list)
        assert len(result) == 2
        assert all(log.user == "admin" for log in result)
        mock_repository.get_by_user.assert_called_once_with("admin")

    def test_get_logs_by_action_success(self):
        mock_repository = MagicMock()
        mock_repository.get_by_action.return_value = [
            AuditLogResponse(
                id="507f1f77bcf86cd799439011",
                user="admin",
                action="ticket_status_changed",
                ticket_id=1,
                details="Status changed to en_progreso",
                timestamp=datetime.now(timezone.utc),
            ),
            AuditLogResponse(
                id="507f1f77bcf86cd799439012",
                user="user1",
                action="ticket_status_changed",
                ticket_id=2,
                details="Status changed to finalizado",
                timestamp=datetime.now(timezone.utc),
            ),
        ]

        service = AuditService(mock_repository)

        result = service.get_logs_by_action("ticket_status_changed")

        assert isinstance(result, list)
        assert len(result) == 2
        assert all(log.action == "ticket_status_changed" for log in result)
        mock_repository.get_by_action.assert_called_once_with("ticket_status_changed")
