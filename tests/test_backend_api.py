from fastapi.testclient import TestClient

from latest_ai_development.backend_api.main import app


client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_create_and_list_items() -> None:
    create_response = client.post(
        "/items",
        json={"name": "crew-backend", "description": "starter item"},
    )
    assert create_response.status_code == 201
    payload = create_response.json()
    assert payload["name"] == "crew-backend"

    list_response = client.get("/items")
    assert list_response.status_code == 200
    assert len(list_response.json()) >= 1

