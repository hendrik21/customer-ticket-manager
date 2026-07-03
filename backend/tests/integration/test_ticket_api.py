import pytest


class TestTicketAPI:
    def test_create_ticket_returns_201(self, client):
        customer_payload = {
            "name": "Juan Perez",
            "email": "juan@example.com",
            "company": "Tech Corp"
        }
        customer_response = client.post("/api/v1/customers/", json=customer_payload)
        customer_id = customer_response.json()["id"]

        ticket_payload = {
            "customer_id": customer_id,
            "title": "Error en login",
            "description": "No puedo iniciar sesion"
        }

        response = client.post("/api/v1/tickets/", json=ticket_payload)

        assert response.status_code == 201
        data = response.json()
        assert data["customer_id"] == customer_id
        assert data["title"] == "Error en login"
        assert data["description"] == "No puedo iniciar sesion"
        assert data["status"] == "pendiente"
        assert "id" in data
        assert "created_at" in data

    def test_create_ticket_customer_not_found_returns_404(self, client):
        ticket_payload = {
            "customer_id": 9999,
            "title": "Error en login",
            "description": "No puedo iniciar sesion"
        }

        response = client.post("/api/v1/tickets/", json=ticket_payload)

        assert response.status_code == 404

    def test_list_tickets_returns_200(self, client):
        customer_payload = {
            "name": "Maria Lopez",
            "email": "maria@example.com",
            "company": "Innovatech"
        }
        customer_response = client.post("/api/v1/customers/", json=customer_payload)
        customer_id = customer_response.json()["id"]

        ticket_payload1 = {
            "customer_id": customer_id,
            "title": "Ticket 1",
            "description": "Descripcion 1"
        }
        ticket_payload2 = {
            "customer_id": customer_id,
            "title": "Ticket 2",
            "description": "Descripcion 2"
        }
        client.post("/api/v1/tickets/", json=ticket_payload1)
        client.post("/api/v1/tickets/", json=ticket_payload2)

        response = client.get("/api/v1/tickets/")

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 2

    def test_get_ticket_by_id_returns_200(self, client):
        customer_payload = {
            "name": "Carlos Ruiz",
            "email": "carlos@example.com",
            "company": "Test Corp"
        }
        customer_response = client.post("/api/v1/customers/", json=customer_payload)
        customer_id = customer_response.json()["id"]

        ticket_payload = {
            "customer_id": customer_id,
            "title": "Problema con factura",
            "description": "La factura tiene un error"
        }
        create_response = client.post("/api/v1/tickets/", json=ticket_payload)
        ticket_id = create_response.json()["id"]

        response = client.get(f"/api/v1/tickets/{ticket_id}")

        assert response.status_code == 200
        data = response.json()
        assert data["id"] == ticket_id
        assert data["title"] == "Problema con factura"

    def test_get_ticket_not_found_returns_404(self, client):
        response = client.get("/api/v1/tickets/9999")

        assert response.status_code == 404

    def test_list_tickets_by_customer_returns_200(self, client):
        customer_payload = {
            "name": "Ana Torres",
            "email": "ana@example.com",
            "company": "Customer Corp"
        }
        customer_response = client.post("/api/v1/customers/", json=customer_payload)
        customer_id = customer_response.json()["id"]

        ticket_payload1 = {
            "customer_id": customer_id,
            "title": "Ticket Cliente 1",
            "description": "Descripcion 1"
        }
        ticket_payload2 = {
            "customer_id": customer_id,
            "title": "Ticket Cliente 2",
            "description": "Descripcion 2"
        }
        client.post("/api/v1/tickets/", json=ticket_payload1)
        client.post("/api/v1/tickets/", json=ticket_payload2)

        response = client.get(f"/api/v1/tickets/customer/{customer_id}")

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 2
        assert all(t["customer_id"] == customer_id for t in data)

    def test_list_tickets_by_customer_not_found_returns_404(self, client):
        response = client.get("/api/v1/tickets/customer/9999")

        assert response.status_code == 404

    def test_update_ticket_status_returns_200(self, client):
        customer_payload = {
            "name": "Pedro Gomez",
            "email": "pedro@example.com",
            "company": "Status Corp"
        }
        customer_response = client.post("/api/v1/customers/", json=customer_payload)
        customer_id = customer_response.json()["id"]

        ticket_payload = {
            "customer_id": customer_id,
            "title": "Ticket para actualizar",
            "description": "Actualizando estado"
        }
        create_response = client.post("/api/v1/tickets/", json=ticket_payload)
        ticket_id = create_response.json()["id"]

        status_payload = {"status": "en_progreso"}
        response = client.patch(f"/api/v1/tickets/{ticket_id}/status", json=status_payload)

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "en_progreso"

    def test_update_ticket_status_to_finished_returns_200(self, client):
        customer_payload = {
            "name": "Laura Martinez",
            "email": "laura@example.com",
            "company": "Finish Corp"
        }
        customer_response = client.post("/api/v1/customers/", json=customer_payload)
        customer_id = customer_response.json()["id"]

        ticket_payload = {
            "customer_id": customer_id,
            "title": "Ticket para finalizar",
            "description": "Finalizando ticket"
        }
        create_response = client.post("/api/v1/tickets/", json=ticket_payload)
        ticket_id = create_response.json()["id"]

        status_payload = {"status": "finalizado"}
        response = client.patch(f"/api/v1/tickets/{ticket_id}/status", json=status_payload)

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "finalizado"

    def test_update_ticket_status_not_found_returns_404(self, client):
        status_payload = {"status": "en_progreso"}
        response = client.patch("/api/v1/tickets/9999/status", json=status_payload)

        assert response.status_code == 404
