#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
t=$(mktemp -d "$PWD/check.XXXXXXXX")
container=""
cleanup() {
    rc=$?
    if [ -n "$container" ]; then docker rm -fv "$container" >/dev/null || true; fi
    rm -rf -- "$t"
    exit "$rc"
}
trap cleanup EXIT
export TMPDIR="$t" TMP="$t" TEMP="$t" UV_PROJECT_ENVIRONMENT="$t/venv" PYTHONDONTWRITEBYTECODE=1
unset TOKEN
uv sync --locked --python 3.12
export PATH="$t/venv/bin:$PATH"
export POSTGRES_PASSWORD="$(openssl rand -hex 16)"
docker compose config -q
container=$(docker run -d -e POSTGRES_PASSWORD -p 127.0.0.1::5432 postgres:16-alpine)
port=$(docker port "$container" 5432/tcp | cut -d: -f2)
export DB_URL="postgresql+psycopg://postgres:$POSTGRES_PASSWORD@127.0.0.1:$port/postgres"
export TEST_DB_URL="$DB_URL"
for i in $(seq 1 30); do
    docker exec "$container" pg_isready -h 127.0.0.1 -U postgres >/dev/null && break
    sleep 1
done
alembic upgrade head
python -m pytest -q --tb=short -o cache_dir="$t/pytest"
