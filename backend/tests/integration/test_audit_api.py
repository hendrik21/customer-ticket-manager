import pytest
from datetime import datetime, timezone
from unittest.mock import MagicMock, patch
from app.schemas.audit import AuditLogResponse


class TestAuditAPI:
    @patch("app.controllers.audit_controller.AuditService")
    def test_list_audit_logs_returns_200(self, mock_service_class, client):
        mock_service = MagicMock()
        mock_service.get_all_logs.return_value = [
            AuditLogResponse(
                id="507f1f77bcf86cd799439011",
                user="admin",
                action="ticket_created",
                ticket_id=1,
                details=None,
                timestamp=datetime.now(timezone.utc),
            ),
        ]
        mock_service_class.return_value = mock_service

        response = client.get("/api/v1/audit/")

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 1

    @patch("app.controllers.audit_controller.AuditService")
    def test_list_audit_logs_by_ticket_returns_200(self, mock_service_class, client):
        mock_service = MagicMock()
        mock_service.get_logs_by_ticket.return_value = [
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
        mock_service_class.return_value = mock_service

        response = client.get("/api/v1/audit/ticket/1")

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 2
        assert all(log["ticket_id"] == 1 for log in data)

    @patch("app.controllers.audit_controller.AuditService")
    def test_list_audit_logs_by_user_returns_200(self, mock_service_class, client):
        mock_service = MagicMock()
        mock_service.get_logs_by_user.return_value = [
            AuditLogResponse(
                id="507f1f77bcf86cd799439011",
                user="admin",
                action="ticket_created",
                ticket_id=1,
                details=None,
                timestamp=datetime.now(timezone.utc),
            ),
        ]
        mock_service_class.return_value = mock_service

        response = client.get("/api/v1/audit/user/admin")

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 1
        assert all(log["user"] == "admin" for log in data)

    @patch("app.controllers.audit_controller.AuditService")
    def test_list_audit_logs_by_action_returns_200(self, mock_service_class, client):
        mock_service = MagicMock()
        mock_service.get_logs_by_action.return_value = [
            AuditLogResponse(
                id="507f1f77bcf86cd799439011",
                user="admin",
                action="ticket_status_changed",
                ticket_id=1,
                details="Status changed to en_progreso",
                timestamp=datetime.now(timezone.utc),
            ),
        ]
        mock_service_class.return_value = mock_service

        response = client.get("/api/v1/audit/action/ticket_status_changed")

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 1
        assert all(log["action"] == "ticket_status_changed" for log in data)
