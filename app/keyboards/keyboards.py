from aiogram.utils.keyboard import InlineKeyboardBuilder, InlineKeyboardMarkup
from aiogram.utils.keyboard import ReplyKeyboardBuilder


def render_inline_keyboard(names_buttons: [list, dict], row=1, reply_mode=False) -> InlineKeyboardMarkup:
    """Составление клавиатуры из списка кнопок,
    names_buttons - Список наименований кнопок, row - количество кнопок в ряд,
    reply_mode - режим клавиатуры (по умолчанию это инлайн режим)"""
    builder = InlineKeyboardBuilder() if not reply_mode else ReplyKeyboardBuilder()
    if reply_mode:
        for name in names_buttons:
            builder.button(text=name)
    else:
        for name, value in names_buttons.items():
            builder.button(text=name, callback_data=value)
    builder.adjust(row)
    return builder.as_markup(resize_keyboard=True)


def create_indent_for_buttons():
    # Думаю в перспективе сделать функцию которая при рендере клавиатуры
    # будет добавлять отступы для корректного отображения
    pass
