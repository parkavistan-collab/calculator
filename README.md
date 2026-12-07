# Tape: Calculator Microservice

A full-stack calculator. A **FastAPI** backend does the maths (Decimal precision, safe expression parsing, batch mode, history) and a **React** frontend shows it as a keypad with a paper-tape history.

![CI](https://github.com/<your-username>/calculator-app/actions/workflows/ci.yml/badge.svg)

## Features
- Add, subtract, multiply, divide, each as its own endpoint plus one smart `/calculate` endpoint
- Safe expression evaluator: `(10 + 5) * 3 / 2`. It uses Python's `ast` module, never `eval()`
- Decimal arithmetic, so `0.1 + 0.2 = 0.3`
- Batch calculations with per-item errors
- History of the last 10 calculations
- Consistent JSON responses and clear errors (`400` for maths errors, `422` for bad input)
- Swagger docs at `/docs`, health check at `/health`
- Keyboard support in the UI, light and dark themes

## Project structure
```
calculator-app/
├── backend/
│   ├── app/
│   │   ├── main.py                  # wiring only: app, CORS, error handlers
│   │   ├── schemas.py               # Pydantic models
│   │   ├── operations/              # one file per operation
│   │   │   ├── addition.py
│   │   │   ├── subtraction.py
│   │   │   ├── multiplication.py
│   │   │   ├── division.py
│   │   │   ├── base.py              # CalculatorError, to_number
│   │   │   └── __init__.py          # registry + calculate()
│   │   ├── routes/                  # one router per operation
│   │   │   ├── addition.py
│   │   │   ├── subtraction.py
│   │   │   ├── multiplication.py
│   │   │   ├── division.py
│   │   │   └── calculator.py        # /calculate, /expression, /batch, /history
│   │   └── services/
│   │       ├── calculation.py       # runs an operation and records history
│   │       ├── expression_parser.py
│   │       └── history.py
│   ├── tests/                       # test_addition.py, test_division.py, ...
│   ├── Dockerfile
│   └── requirements*.txt
├── frontend/
│   ├── src/
│   │   ├── api/client.js            # all HTTP calls
│   │   ├── hooks/useCalculator.js   # state and logic
│   │   ├── components/              # Display, Keypad, Tape
│   │   ├── App.jsx
│   │   └── styles.css
│   ├── Dockerfile
│   └── package.json
├── .github/workflows/ci.yml
└── docker-compose.yml
```

## Run locally
**Backend** (http://localhost:8000/docs)
```bash
cd backend
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload
pytest
```
**Frontend** (http://localhost:5173)
```bash
cd frontend
cp .env.example .env
npm install
npm run dev
```
**Or with Docker**: `docker compose up --build`, then open http://localhost:3000

## API
| Method | Endpoint | Body |
|---|---|---|
| POST | `/api/v1/calculate` | `{"operation":"add","a":10,"b":5}` |
| POST | `/api/v1/add` `/subtract` `/multiply` `/divide` | `{"a":10,"b":5}` |
| POST | `/api/v1/expression` | `{"expression":"(10+5)*3/2"}` |
| POST | `/api/v1/batch` | `{"items":[{"operation":"add","a":1,"b":2}]}` |
| GET / DELETE | `/api/v1/history` | none |
| GET | `/health` | none |

```bash
curl -X POST localhost:8000/api/v1/divide -H "Content-Type: application/json" -d '{"a":10,"b":4}'
# {"status":"success","operation":"divide","expression":"10 ÷ 4","result":2.5}
```
Error example: `{"status":"error","message":"Division by zero is not allowed"}`

## Design decisions
- Routes handle HTTP only and `services/` holds the logic, so the logic is testable without a server.
- The expression parser whitelists AST nodes, so there is no code-injection risk.
- History is in memory. For production, swap `history.py` for Redis or a database.

## License
MIT
