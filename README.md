# Expense Tracker

## Run

```sh
cp .env.example .env
docker compose up --build
```

- [App](http://127.0.0.1:3000)
- [Swagger UI](http://127.0.0.1:8000/docs)

## Tests

```sh
docker compose run --rm --no-deps backend uv run --locked --group dev pytest -q
```

## Alembic

Migrations run automatically on startup.

```sh
docker compose exec backend alembic upgrade head
docker compose exec backend alembic current
```
