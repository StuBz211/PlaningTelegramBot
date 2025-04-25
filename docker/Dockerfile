FROM python:3.12.4-slim-bullseye

WORKDIR /code

RUN apt-get update && apt-get install -y curl && rm -rf /var/lib/apt/lists/*

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

COPY pyproject.toml uv.lock* /code/
COPY /app /code/app

# to apply migration in docker
COPY /alembic /code/alembic
COPY alembic.ini /code/alembic.ini

RUN uv sync

ENTRYPOINT ["uv", "run", "python", "-m", "app.main"]