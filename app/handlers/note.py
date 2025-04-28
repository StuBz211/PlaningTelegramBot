import aiogram.exceptions
from aiogram import types, Router, F, Bot
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext

from app.keyboards import keyboards, buttons
from app.FSM_states import states_groop


router = Router()


@router.message(StateFilter(None), lambda message: message.text in buttons.start_menu)
async def show_notes(message: types.Message, state: FSMContext, bot: Bot):
    await message.answer("Выбран режим заметки",
                         reply_markup=keyboards.render_inline_keyboard(["Меню"], 1, reply_mode=True))
    await message.answer("Заметки:", reply_markup=keyboards.render_inline_keyboard(buttons.title_notes, 1))
    await state.set_state(states_groop.UserStates.NOTE_SELECTED)
    for i in range(100):
        try:
            await bot.delete_message(message.from_user.id, message.message_id - (i+1))
        except aiogram.exceptions.TelegramBadRequest as ex:
            print(ex)
            break


user_messages = {}


@router.callback_query(StateFilter(states_groop.UserStates.NOTE_SELECTED), F.data.in_(buttons.text_notes))
async def selected_note_in_list(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    text = buttons.text_notes[callback.data]
    if user_id not in user_messages:
        sent = await callback.message.answer(text,
                                             reply_markup=keyboards.render_inline_keyboard(buttons.edit_notes))
        user_messages[user_id] = sent.message_id
    else:
        message_id = user_messages[user_id]
        try:
            await callback.bot.edit_message_text(chat_id=callback.message.chat.id, message_id=message_id, text=text,
                                                 reply_markup=keyboards.render_inline_keyboard(buttons.edit_notes))
        except aiogram.exceptions.TelegramBadRequest as ex:
            sent = await callback.message.answer(text,
                                                 reply_markup=keyboards.render_inline_keyboard(buttons.edit_notes))
            user_messages[user_id] = sent.message_id
    await callback.answer()


@router.callback_query(StateFilter(states_groop.UserStates.NOTE_SELECTED), F.data.in_(buttons.edit_notes.values()))
async def edit_note(callback: types.CallbackQuery):
    await callback.answer(callback.data, show_alert=True)


@router.message(F.text == "Меню")
async def return_in_menu(message: types.message, state: FSMContext, bot: Bot):
    await message.answer("Start debug message",
                         reply_markup=keyboards.render_inline_keyboard(buttons.start_menu, 2, reply_mode=True))
    await state.set_state(None)
    for i in range(100):
        try:
            await bot.delete_message(message.from_user.id, message.message_id - (i + 1))
        except aiogram.exceptions.TelegramBadRequest as ex:
            print(ex)
            break
