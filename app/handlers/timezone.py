from aiogram import Router, types
from aiogram.filters import Command, StateFilter
from aiogram.filters.callback_data import CallbackData

from app.keyboards import buttons, keyboards

router = Router()


class UtcCallback(CallbackData, prefix="UTC", sep="+"):
    offset: int


@router.message(Command("timezone"), StateFilter(None))
async def show_timezones(message: types.Message):
    utc_list = {utc.ljust(len(max(buttons.timezones_cis_russia))*2): UtcCallback(offset=offset) for utc, offset in buttons.timezones_cis_russia.items()}
    reply = keyboards.render_inline_keyboard(utc_list, row=1, reply_mode=False)
    await message.answer("select utc:", reply_markup=reply)


@router.callback_query(UtcCallback.filter())
async def set_timezone(callback: types.CallbackQuery):
    #TODO: настроить запись в бд
    await callback.answer()
