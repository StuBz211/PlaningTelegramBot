from aiogram import types, Router
from aiogram.filters import CommandStart, Command

from sqlalchemy.ext.asyncio import AsyncSession

from app.db import users_crud

router = Router()


@router.message(CommandStart())
async def start(message: types.Message, session: AsyncSession):
    user, created = await users_crud.get_or_create(session, user_id=message.from_user.id,)
    await message.answer("Debug message" )


@router.message(Command('help'))
async def help_message(message: types.Message):
    await message.answer(f"Help message with all commands",)


@router.message()
async def handle_all_message(message: types.Message):
    await message.reply('Такой команды нет, /help для помощи.')