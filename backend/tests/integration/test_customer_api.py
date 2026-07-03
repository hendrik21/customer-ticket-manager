import pytest


class TestCustomerAPI:
    def test_create_customer_returns_201(self, client):
        payload = {
            "name": "Juan Perez",
            "email": "juan@example.com",
            "company": "Tech Corp"
        }

        response = client.post("/api/v1/customers/", json=payload)

        assert response.status_code == 201
        data = response.json()
        assert data["name"] == "Juan Perez"
        assert data["email"] == "juan@example.com"
        assert data["company"] == "Tech Corp"
        assert "id" in data
        assert "created_at" in data

    def test_list_customers_returns_200(self, client):
        payload1 = {
            "name": "Cliente 1",
            "email": "cliente1@example.com",
            "company": "Empresa 1"
        }
        payload2 = {
            "name": "Cliente 2",
            "email": "cliente2@example.com",
            "company": "Empresa 2"
        }
        client.post("/api/v1/customers/", json=payload1)
        client.post("/api/v1/customers/", json=payload2)

        response = client.get("/api/v1/customers/")

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 2

    def test_get_customer_by_id_returns_200(self, client):
        payload = {
            "name": "Maria Lopez",
            "email": "maria@example.com",
            "company": "Innovatech"
        }
        create_response = client.post("/api/v1/customers/", json=payload)
        customer_id = create_response.json()["id"]

        response = client.get(f"/api/v1/customers/{customer_id}")

        assert response.status_code == 200
        data = response.json()
        assert data["id"] == customer_id
        assert data["name"] == "Maria Lopez"

    def test_get_customer_not_found_returns_404(self, client):
        response = client.get("/api/v1/customers/9999")

        assert response.status_code == 404

    def test_create_customer_duplicate_email_returns_409(self, client):
        payload = {
            "name": "Juan Perez",
            "email": "juan@example.com",
            "company": "Tech Corp"
        }
        client.post("/api/v1/customers/", json=payload)

        duplicate_payload = {
            "name": "Otro Juan",
            "email": "juan@example.com",
            "company": "Otra Empresa"
        }
        response = client.post("/api/v1/customers/", json=duplicate_payload)

        assert response.status_code == 409

    def test_update_customer_returns_200(self, client):
        payload = {
            "name": "Carlos Ruiz",
            "email": "carlos@example.com",
            "company": "Old Corp"
        }
        create_response = client.post("/api/v1/customers/", json=payload)
        customer_id = create_response.json()["id"]

        update_payload = {
            "name": "Carlos Ruiz Updated",
            "company": "New Corp"
        }
        response = client.put(f"/api/v1/customers/{customer_id}", json=update_payload)

        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "Carlos Ruiz Updated"
        assert data["company"] == "New Corp"

    def test_delete_customer_returns_204(self, client):
        payload = {
            "name": "Ana Torres",
            "email": "ana@example.com",
            "company": "Delete Corp"
        }
        create_response = client.post("/api/v1/customers/", json=payload)
        customer_id = create_response.json()["id"]

        response = client.delete(f"/api/v1/customers/{customer_id}")

        assert response.status_code == 204

        get_response = client.get(f"/api/v1/customers/{customer_id}")
        assert get_response.status_code == 404
