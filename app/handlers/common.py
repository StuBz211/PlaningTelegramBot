from aiogram import types, Router, Bot
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import users_crud
from app.utils import utils
from app.keyboards import keyboards, buttons

router = Router()


@router.message(CommandStart())
async def start(message: types.Message, state: FSMContext, session: AsyncSession):
    user, created = await users_crud.get_or_create(session, user_id=message.from_user.id,)

    rpl_markup = keyboards.render_inline_keyboard(buttons.start_menu, 2, reply_mode=True)
    await message.answer("Start debug message", reply_markup=rpl_markup)
    await state.set_state(None)


@router.message(Command('help'))
async def help_message(message: types.Message):
    await message.answer("Help message with all commands", )


@router.message(Command("clear"))
async def clear_chat(message: types.Message, bot: Bot):
    await utils.message_cleaner(bot, message.from_user.id, message.message_id, hard=True)


@router.message()
async def handle_all_message(message: types.Message):
    await message.reply('Такой команды нет, /help для помощи.')
