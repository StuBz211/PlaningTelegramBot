from aiogram import Router, types, Bot
from aiogram.filters import Command, StateFilter
from aiogram.filters.callback_data import CallbackData
from sqlalchemy.ext.asyncio import AsyncSession

from app.keyboards import buttons, keyboards
from app.db import users_crud
from app.utils import message_cleaner

router = Router()


class TimezoneCallback(CallbackData, prefix="timezone"):
    timezone: str


@router.message(Command("timezone"), StateFilter(None))
async def show_timezones(message: types.Message):
    timezone_buttons_map = {
        pretty_timezone: TimezoneCallback(timezone=timezone)
        for pretty_timezone, timezone in buttons.timezone_map.items()
    }
    reply = keyboards.render_inline_keyboard(timezone_buttons_map, row=2, reply_mode=False)
    await message.answer("Выберите часовой пояс для верного отображения времени:", reply_markup=reply)


@router.callback_query(TimezoneCallback.filter())
async def set_timezone(callback: types.CallbackQuery, callback_data: TimezoneCallback, bot: Bot, session: AsyncSession):
    await users_crud.update(session, pk=callback.from_user.id, timezone=callback_data.timezone)
    await message_cleaner(bot, chat_id=callback.from_user.id, message_id=callback.message.message_id+1, count=2)
    await callback.answer(f"Timezone: {callback_data.timezone}", show_alert=True)
