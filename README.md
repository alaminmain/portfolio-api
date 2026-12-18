# Portfolio API

A small REST API for managing stock holdings, built with **FastAPI** and **pydantic**, covered by automated **pytest** tests.

This is a practice project from my transition from .NET software architect to AI engineer. It is the Python foundation for later LLM, RAG and agent projects. All data is fictional and held in memory.

## Features

- Full CRUD for holdings (list, get, create, update, delete)
- Input validation with pydantic (symbol length, quantity and price must be greater than 0)
- Correct HTTP status codes: `200`, `201`, `204`, `404`, `422`
- Interactive API docs generated automatically (Swagger UI)
- 11 automated tests, including a regression test for duplicate IDs after a delete

## Tech stack

- Python 3.14
- FastAPI, pydantic
- pytest, httpx (via FastAPI's `TestClient`)
- [uv](https://docs.astral.sh/uv/) for dependency and environment management

## Getting started

Requires [uv](https://docs.astral.sh/uv/getting-started/installation/).

```bash
git clone https://github.com/alaminmain/portfolio-api.git
cd portfolio-api
uv sync
uv run fastapi dev src/portfolio_api/main.py
```

The server starts at <http://127.0.0.1:8000>. Open <http://127.0.0.1:8000/docs> for the interactive Swagger UI.

## API endpoints

| Method | Path | Description | Success | Errors |
| --- | --- | --- | --- | --- |
| GET | `/` | Welcome message | 200 | |
| GET | `/holdings` | List all holdings | 200 | |
| GET | `/holdings/{id}` | Get one holding | 200 | 404 |
| POST | `/holdings` | Create a holding | 201 | 422 |
| PUT | `/holdings/{id}` | Replace a holding | 200 | 404, 422 |
| DELETE | `/holdings/{id}` | Delete a holding | 204 | 404 |

### Example

```bash
curl -X POST http://127.0.0.1:8000/holdings \
  -H "Content-Type: application/json" \
  -d '{"symbol": "MSFT", "quantity": 15, "price": 300.0}'
```

Response (`201 Created`):

```json
{"symbol": "MSFT", "quantity": 15, "price": 300.0, "id": 3}
```

Invalid input (for example `"quantity": -5`) returns `422 Unprocessable Entity` with the validation error.

## Running the tests

```bash
uv run pytest -v
```

The tests use FastAPI's `TestClient`, so no server needs to be running. A fixture resets the in-memory data before every test, so tests do not depend on each other or on their order.

## Project structure

```
portfolio-api/
├── src/portfolio_api/
│   └── main.py          # FastAPI app, models and endpoints
├── tests/
│   └── test_holdings.py # pytest tests
├── pyproject.toml
└── uv.lock
```

## What I learned

- Mapping ASP.NET Core concepts to Python: controllers to route decorators, DTOs to pydantic models, xUnit to pytest.
- A test caught a real bug: IDs were generated with `len(holdings) + 1`, which produced duplicates after a delete. They are now generated from the current maximum ID.

## Limitations and next steps

- Data lives in memory and is lost when the server restarts.
- No authentication.
- Planned: persist data in PostgreSQL, add Docker and CI.
