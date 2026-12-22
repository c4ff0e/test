import pytest
from fastapi.testclient import TestClient

URL = "/api/expenses"
OAK = {"X-Account-Id": "1"}
RIVERSIDE = {"X-Account-Id": "2"}
EXPENSE = {
    "date": "2026-12-10",
    "vendor": "North Plumbing",
    "amount": "125.45",
    "note": "Kitchen repair",
}


def test_created_expense_appears_first_in_own_list(client: TestClient):
    response = client.post(URL, headers=OAK, json=EXPENSE)

    assert response.status_code == 200
    created = response.json()
    assert created == {**EXPENSE, "account_id": 1, "id": created["id"]}
    assert client.get(URL, headers=OAK).json()[0] == created
    assert client.get(f"{URL}/{created['id']}", headers=RIVERSIDE).status_code == 404


@pytest.mark.parametrize(("headers", "ids"), [(OAK, [3, 2, 1]), (RIVERSIDE, [5, 4])])
def test_list_contains_only_own_expenses_newest_first(client: TestClient, headers, ids):
    response = client.get(URL, headers=headers)

    assert response.status_code == 200
    assert [expense["id"] for expense in response.json()] == ids


def test_update_own_expense_replaces_fields_and_clears_omitted_note(client: TestClient):
    created = client.post(URL, headers=OAK, json=EXPENSE).json()
    path = f"{URL}/{created['id']}"
    changes = {"date": "2026-12-11", "vendor": "City Electric", "amount": "320.45"}

    response = client.put(path, headers=OAK, json=changes)

    assert response.status_code == 200
    assert response.json() == {**created, **changes, "note": None}
    assert client.get(path, headers=OAK).json() == response.json()


def test_delete_own_expense(client: TestClient):
    response = client.delete(f"{URL}/1", headers=OAK)

    assert response.status_code == 204
    assert response.content == b""
    assert client.get(f"{URL}/1", headers=OAK).status_code == 404


@pytest.mark.parametrize("method", ["GET", "PUT", "DELETE"])
def test_foreign_expense_looks_missing_and_stays_unchanged(client: TestClient, method):
    path = f"{URL}/4"
    original = client.get(path, headers=RIVERSIDE)
    assert original.status_code == 200
    kwargs = {"json": EXPENSE} if method == "PUT" else {}

    foreign = client.request(method, path, headers=OAK, **kwargs)
    missing = client.request(method, f"{URL}/999", headers=OAK, **kwargs)

    assert foreign.status_code == missing.status_code == 404
    assert foreign.json() == missing.json()
    assert client.get(path, headers=RIVERSIDE).json() == original.json()


@pytest.mark.parametrize("headers", [{}, {"X-Account-Id": "999"}, {"X-Account-Id": "abc"}])
@pytest.mark.parametrize(
    ("method", "path"),
    [("GET", ""), ("POST", ""), ("GET", "/1"), ("PUT", "/1"), ("DELETE", "/1")],
)
def test_expenses_require_valid_account(client: TestClient, headers, method, path):
    kwargs = {"json": EXPENSE} if method in ("POST", "PUT") else {}
    response = client.request(method, URL + path, headers=headers, **kwargs)

    assert response.status_code == 401


@pytest.mark.parametrize(("method", "path"), [("POST", ""), ("PUT", "/1")])
@pytest.mark.parametrize(
    ("field", "value"),
    [("amount", "-1"), ("amount", "0"), ("amount", "1.001"), ("vendor", ""), ("vendor", "   ")],
)
def test_invalid_input_returns_422(client: TestClient, method, path, field, value):
    response = client.request(method, URL + path, headers=OAK, json={**EXPENSE, field: value})

    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", field]


@pytest.mark.parametrize(("method", "path"), [("POST", ""), ("PUT", "/1")])
def test_body_cannot_override_account(client: TestClient, method, path):
    before = [client.get(URL, headers=h).json() for h in (OAK, RIVERSIDE)]

    response = client.request(method, URL + path, headers=OAK, json={**EXPENSE, "account_id": 2})

    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "account_id"]
    assert [client.get(URL, headers=h).json() for h in (OAK, RIVERSIDE)] == before
