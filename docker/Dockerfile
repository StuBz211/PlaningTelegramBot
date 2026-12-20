FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:0.8.22 /uv /bin/uv
WORKDIR /code
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev
COPY app/ app/
COPY alembic/ alembic/
COPY alembic.ini .
ENV PATH="/code/.venv/bin:$PATH" PYTHONDONTWRITEBYTECODE=1
USER 10001
CMD ["python", "-m", "app.main"]
