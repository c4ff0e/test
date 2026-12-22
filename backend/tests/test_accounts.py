from fastapi.testclient import TestClient


def test_accounts_are_available_without_header(client: TestClient):
    response = client.get("/api/accounts")

    assert response.status_code == 200
    assert response.json() == [
        {"id": 1, "name": "Oak Street LLC"},
        {"id": 2, "name": "Riverside Homes LLC"},
    ]
