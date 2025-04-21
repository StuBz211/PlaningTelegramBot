from aiogram import types, Router
from aiogram.filters import CommandStart, Command



router = Router()


@router.message(CommandStart())
async def start(message: types.Message):
    await message.answer("Debug message")


@router.message(Command('help'))
async def help_message(message: types.Message):
    await message.answer(f"Help message with all commands",)


@router.message()
async def handle_all_message(message: types.Message):
    await message.reply('Такой команды нет, /help для помощи.')