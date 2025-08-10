FROM python:3.12-slim as base

WORKDIR /app

ENV POETRY_VIRTUALENVS_CREATE=false

COPY pyproject.toml /app/pyproject.toml
COPY poetry.lock /app/poetry.lock
COPY alembic.ini /app/alembic.ini

RUN pip install poetry && poetry install --only main --no-root --no-interaction


FROM base as api

COPY src /app/src
COPY docker/entrypoint.sh .

ENTRYPOINT ["/app/entrypoint.sh"]
