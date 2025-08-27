from datetime import date
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def _register_and_login():
    # Register
    r = client.post("/register", json={"username":"u1","email":"u1@example.com","password":"secret123"})
    assert r.status_code in (200, 201)
    # Login
    r = client.post("/login", data={"username":"u1","password":"secret123"})
    assert r.status_code == 200
    token = r.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

def test_crud_and_report():
    headers = _register_and_login()

    # Create expense
    payload = {"amount": 120.5, "category": "Food", "date": str(date.today()), "description": "Lunch"}
    r = client.post("/expenses", json=payload, headers=headers)
    assert r.status_code == 201
    expense_id = r.json()["id"]

    # List expenses
    r = client.get("/expenses", headers=headers)
    assert r.status_code == 200
    assert len(r.json()) >= 1

    # Update
    r = client.put(f"/expenses/{expense_id}", json={"amount": 150.0}, headers=headers)
    assert r.status_code == 200
    assert r.json()["amount"] == 150.0

    # Report (current month)
    month = date.today().strftime("%Y-%m")
    r = client.get(f"/expenses/report?month={month}", headers=headers)
    assert r.status_code == 200
    assert isinstance(r.json(), list)

    # Delete
    r = client.delete(f"/expenses/{expense_id}", headers=headers)
    assert r.status_code == 204
