# Planning Telegram Bot

A personal Telegram planner for Russian speakers. Send a message with a time to create a reminder. Send plain text to save a note. The first line is the title, subsequent lines are the description.

| Message | Result |
| --- | --- |
| `Купить хлеб` | Saved as a note |
| `Позвонить через 10 минут` | Reminder in ten minutes |
| `12:15 собрание` | Next occurrence of 12:15 in the selected time zone |

## Run the integration demo

With Docker Compose v2, OpenSSL and uv installed, run the following command from the repository root.

```sh
./scripts/check.sh
```

The script creates a temporary PostgreSQL 16 container, runs Alembic migrations and executes pytest. It uses synthetic Telegram updates and a simulated outbound transport. No bot token is needed. The test removes its database and environment on exit.

[Follow the test](app/tests/test_flow.py) through registration, note creation, task persistence and delivery. It moves the deadline into the past and runs the scheduler callback twice to check that the completed reminder is skipped.

## How messages move

```mermaid
flowchart LR
    Telegram -->|Long polling| Dispatcher
    Dispatcher -->|Session per update| Handlers
    Handlers -->|Parse date| Parser[dateparser]
    Handlers -->|Notes and tasks| DB[(PostgreSQL)]
    Scheduler[APScheduler] -->|Fetch due tasks| DB
    Scheduler -->|Send reminder| Telegram
    Scheduler -->|Mark delivered| DB
```

* [Handlers](app/handlers/common.py) receive aiogram updates and interpret the first line of each message.
* [Date parsing](app/utils.py) resolves relative expressions and converts the result to UTC.
* [Delivery](app/tasks.py) records a successful text before sending the optional sticker. Failed texts stay pending for a later poll.

## Run a live bot

Use a fresh Compose project and a test bot from [BotFather](https://t.me/BotFather). Keep the token local. Create a new .env only if one does not already exist.

```sh
umask 077
test -e .env || printf 'POSTGRES_PASSWORD=%s\nTOKEN=\n' "$(openssl rand -hex 24)" > .env
```

Fill TOKEN in .env. The sample stack creates its own database with the planner user and database name. Use an isolated project name to keep older deployments and their volumes separate.

```sh
docker compose -p planner-demo --profile live up --build -d
docker compose -p planner-demo logs -f app
```

Open a private chat, send `/start`, choose a time zone and try `/examples`. Use `/timezone` to change the zone. Stop with `docker compose -p planner-demo --profile live down`. The named database volume survives shutdown.

## Delivery limits

Run one polling instance. Conversation state is in memory. PostgreSQL keeps notes and tasks across restarts. A crash between Telegram accepting a message and the database commit can cause a duplicate. Pending messages are retried on the next poll without a retry limit. The default polling interval for reminders is five seconds.
