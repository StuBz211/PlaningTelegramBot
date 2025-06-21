# PlaningTelegramBot

## local DEV

### Enviroment
install `uv` for virtual enviroments: https://docs.astral.sh/uv/getting-started/installation/#installation-methods

MacOS or Linux
```sh
curl -LsSf https://astral.sh/uv/install.sh | sh
```

create virtual enviroment.
```sh
uv venv 
```
add libs to virtual env
```sh
uv add aiogram==3.20.0
```

install to DEV group
```sh
uv add --group=dev ruff==0.11.6
```

run in uv
```sh
uv run ruff check
```

### Docker 
For docker using you must install [docker](https://docs.docker.com/engine/install/) & [docker compose](https://docs.docker.com/compose/install/)

build image
```shell
docker compose build 
```
> Note
for use environment in docker compose add file `.env`
```shell
touch .env
```
in file you can add variables
```shell
TOKEN=<token>
```


start app 
```shell
docker compose up 
```

start app in detach
```shell
docker compose up -d 
```


### Alembic 
> add db_url variable 

```shell
export DB_URL=postgresql+psycopg://postgres:postgres@localhost:5432/postgres
```

make migration
```shell
uv run alembic revision -m init_user --autogenerate
```
apply migration

```shell
uv run alembic upgrade 0001
```
unapply migraiont

```shell
uv run alembic downgrade 0001
```

#### Alembic in docker compose 
```shell
docker compose exec app uv run alembic upgrade 0001 

```

### Test
Start all test
```shell
uv run pytes
```
