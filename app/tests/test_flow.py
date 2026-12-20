"""Use only a fresh database created for this test."""
import asyncio
import os
from datetime import UTC, datetime, timedelta
from unittest.mock import AsyncMock

import pytest
from aiogram import Bot
from aiogram.types import Update
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from app.db.crud import notes_crud, tasks_crud
from app.main import create_dispatcher
from app.tasks import Reminder


@pytest.mark.skipif(not os.getenv("TEST_DB_URL"), reason="Needs disposable PostgreSQL")
def test_telegram_flow():
    asyncio.run(run_flow())


async def run_flow():
    engine = create_async_engine(os.environ["TEST_DB_URL"])
    pool = async_sessionmaker(engine, expire_on_commit=False)
    dp = create_dispatcher(pool)
    bot = Bot("100:fake", session=AsyncMock())
    try:
        for i, text in enumerate(["/start", "Купить хлеб", "Позвонить через 10 минут"], 1):
            update = Update.model_validate({
                "update_id": i,
                "message": {
                    "message_id": i, "date": int(datetime.now(UTC).timestamp()),
                    "chat": {"id": 42, "type": "private"},
                    "from": {"id": 42, "is_bot": False, "first_name": "Demo"},
                    "text": text,
                },
            })
            await dp.feed_update(bot, update)
        async with pool() as session:
            note, = await notes_crud.filter_by(session, user_id=42)
            task, = await tasks_crud.filter_by(session, user_id=42)
            assert note.title == "Купить хлеб"
            assert task.title == "Позвонить через 10 минут"
            assert not task.is_done
            task.due_date = datetime.now(UTC).replace(tzinfo=None) - timedelta(minutes=1)
            await session.commit()
        bot.session.reset_mock()
        reminder = Reminder(bot, pool)
        await reminder.remind()
        await reminder.remind()
        sent = [call.args[1] for call in bot.session.await_args_list if hasattr(call.args[1], "text")]
        assert len(sent) == 1 and sent[0].chat_id == 42 and "Позвонить" in sent[0].text
        async with pool() as session:
            task, = await tasks_crud.filter_by(session, user_id=42)
            assert task.is_done
    finally:
        await bot.session.close()
        await engine.dispose()
