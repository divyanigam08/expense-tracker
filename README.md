# Expense Tracker API

A simple FastAPI backend for tracking expenses with JWT auth and a monthly report.

## Features
- Register & login with JWT
- CRUD expenses (amount, category, date, description)
- Monthly report by category (`/expenses/report?month=YYYY-MM`)
- SQLAlchemy ORM (SQLite for dev by default; Postgres via Docker)
- Swagger/OpenAPI docs at `/docs`
- Basic tests with `pytest`

## Project Structure
```
expense-tracker/
├─ app/
│  ├─ main.py
│  ├─ core/
│  │  ├─ config.py
│  │  └─ security.py
│  ├─ db/
│  │  ├─ database.py
│  │  ├─ models.py
│  │  ├─ schemas.py
│  │  └─ deps.py
│  └─ routers/
│     ├─ auth.py
│     ├─ expenses.py
│     └─ health.py
├─ tests/
│  ├─ test_health.py
│  └─ test_auth_and_expenses.py
├─ .env.example
├─ .gitignore
├─ requirements.txt
├─ Dockerfile
├─ docker-compose.yml
└─ README.md
```

## Run Locally (SQLite)
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
# source venv/bin/activate

pip install -r requirements.txt
cp .env.example .env  # or create your own
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs

## Run with Docker + PostgreSQL
```bash
docker compose up --build
```
Then open http://localhost:8000/docs

## API Quickstart

1) Register
```bash
curl -X POST http://localhost:8000/register -H "Content-Type: application/json" -d '{"username":"alice","email":"alice@example.com","password":"secret123"}'
```

2) Login
```bash
curl -X POST http://localhost:8000/login -H "Content-Type: application/x-www-form-urlencoded" -d "username=alice&password=secret123"
# => {"access_token": "...", "token_type": "bearer"}
```

3) Create an expense
```bash
TOKEN=... # paste access_token here
curl -X POST http://localhost:8000/expenses -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -d '{"amount": 99.5, "category": "Food", "date": "2025-08-25", "description": "Lunch"}'
```

4) List expenses
```bash
curl -H "Authorization: Bearer $TOKEN" http://localhost:8000/expenses
```

5) Monthly report
```bash
curl -H "Authorization: Bearer $TOKEN" "http://localhost:8000/expenses/report?month=2025-08"
```

6) Update an expense
```bash
curl -X PUT http://localhost:8000/expenses/1 -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -d '{"amount": 120.0}'
```

7) Delete an expense
```bash
curl -X DELETE http://localhost:8000/expenses/1 -H "Authorization: Bearer $TOKEN"
```

## Testing
```bash
pytest -q
```

> **Note:** The tests use the same SQLite database file by default. For isolation, you can adapt `app.db.database` to point to an in-memory SQLite for tests.
