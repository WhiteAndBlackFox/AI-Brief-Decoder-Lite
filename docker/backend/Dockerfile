FROM python:3.12-slim AS base

COPY --from=ghcr.io/astral-sh/uv:0.11.28 /uv /uvx /usr/local/bin/

WORKDIR /app

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    PATH="/app/.venv/bin:$PATH"

# Dependency layer: cached as long as pyproject.toml/uv.lock don't change.
COPY backend/pyproject.toml backend/uv.lock ./


FROM base AS deps-dev
RUN uv sync --frozen --group dev --group docker

FROM base AS deps-prod
RUN uv sync --frozen --no-dev --group docker


FROM deps-dev AS builder-dev
COPY backend/app ./app
COPY backend/alembic ./alembic
COPY backend/alembic.ini ./alembic.ini
COPY backend/tests ./tests

FROM deps-prod AS builder-prod
COPY backend/app ./app
COPY backend/alembic ./alembic
COPY backend/alembic.ini ./alembic.ini


FROM python:3.12-slim AS dev

WORKDIR /app

COPY --from=builder-dev /app /app
COPY docker/supervisords/supervisord.dev.conf /etc/supervisor/supervisord.conf

ENV PATH="/app/.venv/bin:$PATH"

EXPOSE 8000

CMD ["supervisord", "-c", "/etc/supervisor/supervisord.conf"]


FROM python:3.12-slim AS prod

WORKDIR /app

COPY --from=builder-prod /app /app
COPY docker/supervisords/supervisord.prod.conf /etc/supervisor/supervisord.conf

ENV PATH="/app/.venv/bin:$PATH"

EXPOSE 8000

CMD ["supervisord", "-c", "/etc/supervisor/supervisord.conf"]