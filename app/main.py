import asyncio

from aiogram import Bot, Dispatcher


from app.config import TOKEN
from app.handlers import  common_router


async def init():
    pass


async def main():
    bot = Bot(token=TOKEN)

    dp = Dispatcher()
    dp.include_routers(
        common_router,
    )
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())