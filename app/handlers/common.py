from aiogram import types, Router, Bot, F
from aiogram.filters import CommandStart, Command, StateFilter
from aiogram.fsm.context import FSMContext

from sqlalchemy.ext.asyncio import AsyncSession

from app.db import users_crud, tasks_crud, notes_crud
from app import utils
from app.keyboards import keyboards, buttons
from app.handlers.timezone import show_timezones
from app import templates

router = Router()


@router.message(CommandStart())
async def start(message: types.Message, state: FSMContext, session: AsyncSession, bot: Bot):
    user, created = await users_crud.get_or_create(
        session,
        user_id=message.from_user.id,
        username=message.from_user.username,
        first_name=message.from_user.first_name,
        last_name=message.from_user.last_name
    )
    rpl_markup = keyboards.render_inline_keyboard(buttons.start_menu, 2, reply_mode=True)
    await message.answer(templates.START.message, reply_markup=rpl_markup)
    await bot.send_sticker(message.from_user.id, sticker=templates.START.sticker)
    if not user.timezone:
        await show_timezones(message)
    await state.set_state(None)


@router.message(Command("help"))
async def help_message(message: types.Message):
    await message.answer(templates.HELP.message)


@router.message(Command("examples"))
async def examples_message(message: types.Message):
    await message.answer(templates.EXAMPLES.message)


@router.message(Command("clear"))
async def clear_chat(message: types.Message, bot: Bot):
    await utils.message_cleaner(bot, message.from_user.id, message.message_id, hard=True)


@router.message(F.text == "Меню")
async def return_to_menu(message: types.Message, state: FSMContext):
    reply = keyboards.render_inline_keyboard(buttons.start_menu, 2, reply_mode=True)
    await message.answer(templates.MENU.message, reply_markup=reply)
    await state.set_state(None)


@router.message()  # TODO fix part with state # StateFilter(None))
async def handler(message: types.Message, session: AsyncSession, bot: Bot):
    user = await users_crud.get(session, user_id=message.from_user.id)
    title, *descriptions = message.text.split('\n')
    due_date = utils.parse_user_datetime(title, user.timezone)
    description = '\n'.join(descriptions) or title

    if due_date:
        task = await tasks_crud.create(
            session,
            user_id=message.from_user.id,
            title=title,
            due_date=due_date,
            description=description
        )
        due_date_for_message = utils.convert_dt_to_tz(task.due_date, user.timezone)
        await message.answer(templates.TASK_INIT.message.format(task.title, utils.format_date(due_date_for_message)))
        await bot.send_sticker(message.from_user.id,
                               sticker=templates.TASK_INIT.sticker)
    else:
        note = await notes_crud.create(
            session,
            user_id=message.from_user.id,
            title=title,
            description=description
        )
        await message.answer(templates.NOTE_INIT.message.format(note.title), show_alert=True)
        await bot.send_sticker(message.from_user.id,
                               sticker=templates.NOTE_INIT.sticker)
