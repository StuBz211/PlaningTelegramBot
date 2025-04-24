from aiogram.utils.keyboard import InlineKeyboardBuilder, InlineKeyboardMarkup
from aiogram.utils.keyboard import ReplyKeyboardBuilder, ReplyKeyboardMarkup


def render_inline_keyboard(names_buttons: list[str], row: int, reply_mode=False) -> InlineKeyboardMarkup:
    """Составление клавиатуры из списка кнопок,
    names_buttons - Список наименований кнопок, row - количество кнопок в ряд,
    reply_mode - режим клавиатуры (по умолчанию это инлайн режим)"""
    builder = InlineKeyboardBuilder() if not reply_mode else ReplyKeyboardBuilder()
    for name in names_buttons:
        if reply_mode:
            builder.button(text=name)
        else:
            builder.button(text=name, callback_data=name)
    builder.adjust(row)
    return builder.as_markup(resize_keyboard=True)
