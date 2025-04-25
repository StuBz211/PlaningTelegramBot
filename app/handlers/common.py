from aiogram import types, Router
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext

from sqlalchemy.ext.asyncio import AsyncSession


from app.db import User
import app.handlers.note
from app.keyboards import keyboards, buttons

router = Router()


@router.message(CommandStart())
async def start(message: types.Message, state: FSMContext):
    # TODO release get_or_create to avoid duplicates or errors.
    # session.add(User(user_id=message.from_user.id))
    # await session.commit()
    await message.answer("Start debug message",
                         reply_markup=keyboards.render_inline_keyboard(buttons.start_menu, 2, reply_mode=True))
    await state.set_state(None)


@router.message(Command('help'))
async def help_message(message: types.Message):
    await message.answer(f"Help message with all commands", )


@router.message()
async def handle_all_message(message: types.Message):
    await message.reply('Такой команды нет, /help для помощи.')
