import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from app.config import TOKEN
from app.handlers import common, note, task

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger()


async def init():
    pass


async def main():
    bot = Bot(token=TOKEN)
    storage = MemoryStorage()

    dp = Dispatcher(storage=storage)
    dp.include_routers(
        note.router,
        common.router
    )
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
