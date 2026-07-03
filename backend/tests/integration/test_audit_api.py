import pytest
from datetime import datetime, timezone
from app.schemas.audit import AuditLogCreate


class TestAuditAPI:
    def test_list_audit_logs_returns_200(self, client, audit_service):
        audit_service.log_action(
            user="admin",
            action="ticket_created",
            ticket_id=1,
            details="New ticket created",
        )

        response = client.get("/api/v1/audit/")

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 1
        assert data[0]["user"] == "admin"
        assert data[0]["action"] == "ticket_created"

    def test_list_audit_logs_by_ticket_returns_200(self, client, audit_service):
        audit_service.log_action(
            user="admin",
            action="ticket_created",
            ticket_id=1,
            details="New ticket created",
        )
        audit_service.log_action(
            user="user1",
            action="ticket_status_changed",
            ticket_id=1,
            details="Status changed to en_progreso",
        )
        audit_service.log_action(
            user="admin",
            action="ticket_created",
            ticket_id=2,
            details="Another ticket",
        )

        response = client.get("/api/v1/audit/ticket/1")

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 2
        assert all(log["ticket_id"] == 1 for log in data)

    def test_list_audit_logs_by_user_returns_200(self, client, audit_service):
        audit_service.log_action(
            user="admin",
            action="ticket_created",
            ticket_id=1,
            details="New ticket created",
        )
        audit_service.log_action(
            user="admin",
            action="ticket_status_changed",
            ticket_id=1,
            details="Status changed to en_progreso",
        )
        audit_service.log_action(
            user="user1",
            action="ticket_created",
            ticket_id=2,
            details="Another ticket",
        )

        response = client.get("/api/v1/audit/user/admin")

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 2
        assert all(log["user"] == "admin" for log in data)

    def test_list_audit_logs_by_action_returns_200(self, client, audit_service):
        audit_service.log_action(
            user="admin",
            action="ticket_status_changed",
            ticket_id=1,
            details="Status changed to en_progreso",
        )
        audit_service.log_action(
            user="user1",
            action="ticket_status_changed",
            ticket_id=2,
            details="Status changed to finalizado",
        )
        audit_service.log_action(
            user="admin",
            action="ticket_created",
            ticket_id=3,
            details="New ticket",
        )

        response = client.get("/api/v1/audit/action/ticket_status_changed")

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 2
        assert all(log["action"] == "ticket_status_changed" for log in data)

    def test_list_audit_logs_empty_returns_200(self, client):
        response = client.get("/api/v1/audit/")

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 0
