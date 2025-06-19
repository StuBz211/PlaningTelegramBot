import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from apscheduler.schedulers.asyncio import AsyncIOScheduler

from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

from app.config import TOKEN, DB_URL, REMINDER_INTERVAL
from app.middleware.database import DatabaseSessionMiddleware
from app.handlers import common, note, task, timezone
from app.tasks import Reminder

logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(name)s: %(message)s")
logging.getLogger("apscheduler.executors.default").disabled = True


def get_db_session():
    engine = create_async_engine(url=DB_URL, echo=False)
    session_maker = async_sessionmaker(engine, expire_on_commit=False)
    return session_maker


def start_scheduler(bot):
    scheduler = AsyncIOScheduler()  # Запись постов в БД по расписанию

    reminder = Reminder(bot, get_db_session())
    scheduler.add_job(reminder.remind, 'interval', seconds=REMINDER_INTERVAL)
    scheduler.start()


async def main():
    bot = Bot(token=TOKEN)
    storage = MemoryStorage()

    dp = Dispatcher(storage=storage)
    dp.include_routers(
        timezone.router,
        note.router,
        task.router,
        common.router,
    )

    dp.update.middleware(
        DatabaseSessionMiddleware(session_pool=get_db_session())
    )

    start_scheduler(bot)
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
