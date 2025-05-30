from aiogram import Router, types, Bot
from aiogram.filters import Command, StateFilter
from aiogram.filters.callback_data import CallbackData
from sqlalchemy.ext.asyncio import AsyncSession

from app.keyboards import buttons, keyboards
from app.db import users_crud
from app.utils import message_cleaner

router = Router()


class UtcCallback(CallbackData, prefix="UTC", sep="+"):
    offset: int


@router.message(Command("timezone"), StateFilter(None))
async def show_timezones(message: types.Message):
    utc_list = {utc.ljust(len(max(buttons.timezones_cis_russia))*2): UtcCallback(offset=offset) for utc, offset in buttons.timezones_cis_russia.items()}
    reply = keyboards.render_inline_keyboard(utc_list, row=1, reply_mode=False)
    await message.answer("select utc:", reply_markup=reply)


@router.callback_query(UtcCallback.filter())
async def set_timezone(callback: types.CallbackQuery, bot: Bot, session: AsyncSession):
    await users_crud.update(session, pk=callback.from_user.id, timezone=callback.data)
    await message_cleaner(bot, chat_id=callback.from_user.id, message_id=callback.message.message_id+1, count=2)
    await callback.answer(f"Timezone: {callback.data}", show_alert=True)
