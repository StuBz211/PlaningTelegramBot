import asyncio
import logging

from aiogram import Bot, Dispatcher

from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

from app.config import TOKEN, DB_URL
from app.middleware.database import DatabaseSessionMiddleware
from app.config import TOKEN
from app.handlers import common, note, task

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger()


async def init():
    pass


def get_db_session():
    engine = create_async_engine(url=DB_URL, echo=True)
    session_maker = async_sessionmaker(engine, expire_on_commit=False)
    return session_maker


async def main():
    bot = Bot(token=TOKEN)

    dp = Dispatcher()
    dp.include_routers(
        note.router,
        common.router
    )

    dp.update.middleware(
        DatabaseSessionMiddleware(session_pool=get_db_session())
    )
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
