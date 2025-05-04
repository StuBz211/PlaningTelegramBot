import aiogram.exceptions
from aiogram import types, Router, F, Bot
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext

from app.keyboards import keyboards, buttons
from app.FSM_states import states_groop
from app.utils import utils

router = Router()


@router.message(StateFilter(None), lambda message: message.text in buttons.start_menu)
async def show_notes(message: types.Message, state: FSMContext, bot: Bot):
    await message.answer("Выбран режим заметки",
                         reply_markup=keyboards.render_inline_keyboard(["Меню"], 1, reply_mode=True))
    sent = await message.answer("Заметки:", reply_markup=keyboards.render_inline_keyboard(buttons.title_notes, 1))
    await state.set_state(states_groop.UserStates.NOTE_SELECTED)
    await state.update_data(inline_message_id=sent.message_id)
    await utils.message_cleaner(bot, message.from_user.id, message.message_id)


# user_messages = {}


@router.callback_query(StateFilter(states_groop.UserStates.NOTE_SELECTED), F.data.in_(buttons.text_notes))
async def selected_note_in_list(callback: types.CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id
    text = buttons.text_notes[callback.data]
    await state.update_data(
        title_note=callback.data,
        chat_id=callback.message.chat.id
    )
    data = await state.get_data()
    if "user_id" not in data:
        sent = await callback.message.answer(text,
                                             reply_markup=keyboards.render_inline_keyboard(buttons.edit_notes))
        await state.update_data(user_id=sent.message_id)
    else:
        message_id = data["user_id"]
        try:
            await callback.bot.edit_message_text(chat_id=callback.message.chat.id, message_id=message_id, text=text,
                                                 reply_markup=keyboards.render_inline_keyboard(buttons.edit_notes))
        except aiogram.exceptions.TelegramBadRequest as ex:
            sent = await callback.message.answer(text,
                                                 reply_markup=keyboards.render_inline_keyboard(buttons.edit_notes))
            await state.update_data(user_id=sent.message_id)
    await callback.answer()

    print(data)


@router.callback_query(StateFilter(states_groop.UserStates.NOTE_SELECTED), F.data.in_(buttons.edit_notes.values()))
async def edit_note(callback: types.CallbackQuery, state: FSMContext, bot: Bot):
    data = await state.get_data()
    if callback.data == "del_note":
        for key, value in list(buttons.title_notes.items()):
            if value == data["title_note"]:
                del buttons.title_notes[key]
        del buttons.text_notes[data.get("title_note")]

        await bot.edit_message_reply_markup(
            chat_id=data["chat_id"],
            message_id=data["inline_message_id"],
            reply_markup=keyboards.render_inline_keyboard(buttons.title_notes)
        )

    await callback.answer(f"{callback.data}: {data.get("title_note")}", show_alert=False)

    print(buttons.title_notes)
    print(buttons.text_notes)


@router.message(F.text == "Меню")
async def return_in_menu(message: types.message, state: FSMContext, bot: Bot):
    await message.answer("Start debug message",
                         reply_markup=keyboards.render_inline_keyboard(buttons.start_menu, 2, reply_mode=True))
    await state.set_state(None)
    await utils.message_cleaner(bot, message.from_user.id, message.message_id)
