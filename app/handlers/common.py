from aiogram import types, Router, Bot
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext

from sqlalchemy.ext.asyncio import AsyncSession

from app.db import users_crud, tasks_crud
from app import utils
from app.keyboards import keyboards, buttons
from app.utils import handle_message

router = Router()


@router.message(CommandStart())
async def start(message: types.Message, state: FSMContext, session: AsyncSession):
    user, created = await users_crud.get_or_create(session, user_id=message.from_user.id,)
    rpl_markup = keyboards.render_inline_keyboard(buttons.start_menu, 2, reply_mode=True)
    await message.answer("Start debug message", reply_markup=rpl_markup)
    await state.set_state(None)


@router.message()
async def handler(message: types.Message, state: FSMContext, session: AsyncSession):
    result = handle_message(message.text)
    if result['is_task']:
        # TODO add pydantic for data validation and transformation
        await tasks_crud.create(
            session,
            user_id=message.from_user.id,
            title=result['title'],
            due_date=result['due_date'],
            description=result.get('description', result['title'])
        )
        await message.answer("Задача добавлена")
    elif result['is_note']:
        await message.answer("Заметки в разработке!")
    else:
        await message.answer("Упс!")




@router.message(Command('help'))
async def help_message(message: types.Message):
    await message.answer("Help message with all commands", )


@router.message(Command("clear"))
async def clear_chat(message: types.Message, bot: Bot):
    await utils.message_cleaner(bot, message.from_user.id, message.message_id, hard=True)


@router.message()
async def handle_all_message(message: types.Message, *args, **kwargs):
    await message.reply('Такой команды нет, /help для помощи.')
