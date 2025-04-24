from app.keyboards import keyboards

from aiogram import types, Router, F
from aiogram.filters import CommandStart, Command

router = Router()


@router.message(CommandStart())
async def start(message: types.Message):
    start_buttons_menu = [
        "/note",
        "/task"
    ]
    await message.answer("Start debug message",
                         reply_markup=keyboards.render_inline_keyboard(start_buttons_menu, 2, reply_mode=True))


@router.message(Command('help'))
async def help_message(message: types.Message):
    await message.answer(f"Help message with all commands", )


@router.message(Command('note'))
async def show_note_buttons(message: types.Message):
    """Кнопки управления заметками"""
    names_buttons = [
        "Редактировать заметку",
        "Удалить заметку"
    ]
    await message.answer("Выбран режим заметок", reply_markup=types.ReplyKeyboardRemove())
    await message.answer(
        """
Сегодня самый лучший день
Чтобы быть собой
На сборы времени нет
Прыгаю за порог босой

""",
        reply_markup=keyboards.render_inline_keyboard(names_buttons, 2)
    )


@router.callback_query(F.data == "Редактировать заметку")
async def reaction_for_but(callback: types.CallbackQuery):
    await callback.answer(
        text="Действия заданные кнопками",
        show_alert=True
    )


@router.message()
async def handle_all_message(message: types.Message):
    await message.reply('Такой команды нет, /help для помощи.')
