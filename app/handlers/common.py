from aiogram import types, Router, F, Bot
from aiogram.filters import CommandStart, Command, StateFilter
from aiogram.fsm.context import FSMContext

from app.keyboards import keyboards, buttons
from app.FSM_states import states_groop

router = Router()


@router.message(CommandStart())
async def start(message: types.Message, state: FSMContext):
    await message.answer("Start debug message",
                         reply_markup=keyboards.render_inline_keyboard(buttons.start_menu, 2, reply_mode=True))
    await state.set_state(None)


@router.message(Command('help'))
async def help_message(message: types.Message):
    await message.answer(f"Help message with all commands", )


@router.message(StateFilter(None), lambda message: message.text in buttons.start_menu)
async def show_notes(message: types.Message, state: FSMContext, bot: Bot):
    await message.answer("Выбран режим заметки",
                         reply_markup=keyboards.render_inline_keyboard(["Меню"], 1, reply_mode=True))
    await message.answer("Заметки:", reply_markup=keyboards.render_inline_keyboard(buttons.title_notes, 1))
    await state.set_state(states_groop.UserStates.NOTE_SELECTED)
    for i in range(1, 3):
        await bot.delete_message(message.from_user.id, message.message_id - i)


@router.callback_query(StateFilter(states_groop.UserStates.NOTE_SELECTED), F.data.in_(buttons.text_notes))
async def reaction_for_but(callback: types.CallbackQuery):
    await callback.answer(
        text=f"{callback.data}",
        show_alert=True
    )


@router.message(F.text == "Меню")
async def return_in_menu(message: types.message, state: FSMContext, bot: Bot):
    await message.answer("Start debug message",
                         reply_markup=keyboards.render_inline_keyboard(buttons.start_menu, 2, reply_mode=True))
    await state.set_state(None)
    for i in range(1, 4):
        await bot.delete_message(message.from_user.id, message.message_id - i)

# @router.message()
# async def handle_all_message(message: types.Message):
#     await message.reply('Такой команды нет, /help для помощи.')
