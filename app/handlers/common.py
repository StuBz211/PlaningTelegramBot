from aiogram import types, Router, Bot, F
from aiogram.filters import CommandStart, Command, StateFilter
from aiogram.fsm.context import FSMContext

from sqlalchemy.ext.asyncio import AsyncSession

from app.db import users_crud, tasks_crud, notes_crud
from app import utils
from app.keyboards import keyboards, buttons
from app.utils import extract_date
from app.handlers.timezone import show_timezones

router = Router()


@router.message(CommandStart())
async def start(message: types.Message, state: FSMContext, session: AsyncSession):
    user, created = await users_crud.get_or_create(
        session,
        user_id=message.from_user.id,
        username=message.from_user.username,
        first_name=message.from_user.first_name,
        last_name=message.from_user.last_name
    )
    rpl_markup = keyboards.render_inline_keyboard(buttons.start_menu, 2, reply_mode=True)
    await message.answer("Start debug message", reply_markup=rpl_markup)
    if not user.timezone:
        await message.answer("Please select your timezone.")
        await show_timezones(message)
    await state.set_state(None)


@router.message(Command('help'))
async def help_message(message: types.Message):
    await message.answer("Help message with all commands", )


@router.message(Command("clear"))
async def clear_chat(message: types.Message, bot: Bot):
    await utils.message_cleaner(bot, message.from_user.id, message.message_id + 1, hard=True)


@router.message(F.text == "Меню")
async def return_to_menu(message: types.Message, bot: Bot, state: FSMContext):
    reply = keyboards.render_inline_keyboard(buttons.start_menu, 2, reply_mode=True)
    await message.answer("Меню:", reply_markup=reply)
    await utils.message_cleaner(bot, message.from_user.id, message.message_id)
    await state.set_state(None)


@router.message(StateFilter(None))
async def handler(message: types.Message, session: AsyncSession):
    # separate message by newline
    title, *descriptions = message.text.split('\n')
    due_date = extract_date(title)
    description = '\n'.join(descriptions) or title

    if due_date:
        task = await tasks_crud.create(
            session,
            user_id=message.from_user.id,
            title=title,
            due_date=due_date,
            description=description
        )
        await message.answer(f"Задача добавлена: {task.title}")
    else:
        note = await notes_crud.create(
            session,
            user_id=message.from_user.id,
            title=title,
            description=description
        )
        await message.answer(f"Заметка добавлена: {note.title}", show_alert=True)
