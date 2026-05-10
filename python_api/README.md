# Python chatbot app

## How to run the app
```
uv run uvicorn app.main:app --reload
```

## Package manager

This app uses uv package manager. So you can just run uv sync to get all the packages.

## Migrations

To create a new migration based on the schema, we need to run 

```
uv run alembic revision --autogenerate -m "create users table"
```

And then to run the migrations, we need to run 

```
uv run alembic upgrade head
```

## Worker

Using celery worker to run jobs. In order to run the jobs through worker, execute the following command

```
uv run celery -A app.core.celery_app worker --loglevel=info
```

## Ruff formatting

```
uv run ruff format .          # format
uv run ruff check . --fix     # lint + auto-fix
```
