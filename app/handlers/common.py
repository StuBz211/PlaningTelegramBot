from app.keyboards import inline_buttons

from aiogram import types, Router, F
from aiogram.filters import CommandStart, Command

router = Router()


@router.message(CommandStart())
async def start(message: types.Message):
    await message.answer("Debug message")


@router.message(Command('help'))
async def help_message(message: types.Message):
    await message.answer(f"Help message with all commands", )


@router.message(Command('note'))
async def show_note_buttons(message: types.Message):
    """Кнопки управления заметками"""
    buttons = [
        "Редактировать заметку",
        "Удалить заметку"
    ]
    await message.answer(
        """
Сегодня самый лучший день
Чтобы быть собой
На сборы времени нет
Прыгаю за порог босой
""",
        reply_markup=await inline_buttons.keyboard(buttons, 2)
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
