from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import InlineKeyboardButton


async def keyboard(buttons: list[str], row: int):
    builder = InlineKeyboardBuilder()
    for el in buttons:
        builder.button(text=el, callback_data=el)
    builder.adjust(row)
    return builder.as_markup()




