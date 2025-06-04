from enum import Enum

from aiogram.filters.callback_data import CallbackData
from aiogram import types, Router, F, Bot
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from sqlalchemy.ext.asyncio import AsyncSession

from app.keyboards import keyboards, BUTTON_NOTE
from app.FSM_states.states_groop import MenuState, NoteState
from app.db import notes_crud
from app import utils

router = Router()


class Action(str, Enum):
    DETAIL = "note_detail"
    EDIT = "note_done"
    REMOVE = "note_remove"
    RETURN = "note_return"


class NoteCallback(CallbackData, prefix="note"):
    action: Action
    note_id: int


@router.message(F.text == BUTTON_NOTE)
async def list_tasks(message: types.Message, bot: Bot, state: FSMContext, session: AsyncSession):
    await state.set_state(MenuState.NOTE_SELECTED)
    notes = await notes_crud.filter_by(session, user_id=message.from_user.id)
    notes = {note.title: NoteCallback(action=Action.DETAIL, note_id=note.pk) for note in notes}
    reply = keyboards.render_inline_keyboard(notes, 1, reply_mode=False)
    await utils.message_cleaner(bot, message.from_user.id, message.message_id)
    await message.answer("-"*30,   # Разделитель к которому привязана кнопка меню (в дальнейшем пагинация)
                         reply_markup=keyboards.render_inline_keyboard(["Меню"], reply_mode=True))
    await message.answer("Заметки:", reply_markup=reply)


@router.callback_query(NoteCallback.filter(F.action == Action.DETAIL), StateFilter(MenuState.NOTE_SELECTED))
async def detail_notes(callback: types.CallbackQuery, callback_data: NoteCallback, session: AsyncSession):
    note = await notes_crud.get(session, pk=callback_data.note_id)

    edit_note_key = {
        'Изменить': NoteCallback(action=Action.EDIT, note_id=note.pk),
        'Удалить': NoteCallback(action=Action.REMOVE, note_id=note.pk)
    }
    reply = keyboards.render_inline_keyboard(edit_note_key, row=2, reply_mode=False)
    await callback.message.answer(f"""Заметка {note.title}:\n{note.description}""", reply_markup=reply)


@router.callback_query(NoteCallback.filter(F.action == Action.EDIT), StateFilter(MenuState.NOTE_SELECTED))
async def select_edit_note(callback_query: types.CallbackQuery, callback_data: NoteCallback, state: FSMContext, bot: Bot):
    await state.set_state(NoteState.EDIT_NOTE)
    await state.update_data(note_pk=callback_data.note_id)
    await bot.send_message(callback_query.from_user.id, "Напишите отредактированный текст заметки")


@router.message(StateFilter(NoteState.EDIT_NOTE))
async def edit_note(message: types.Message, state: FSMContext, session: AsyncSession):
    edited_text = message.text
    note_state_data = await state.get_data()
    edited_note = await notes_crud.update(session, pk=note_state_data["note_pk"], description=edited_text)
    # FIXME: При изменении описания, заметка перемещается в низ списка без изменений первичного ключа
    await message.answer(f"Заметка: {edited_note.title} изменена!", show_alert=True)
    await state.set_state(MenuState.NOTE_SELECTED)


@router.callback_query(NoteCallback.filter(F.action == Action.REMOVE), StateFilter(MenuState.NOTE_SELECTED))
async def remove_note(callback: types.CallbackQuery, callback_data: NoteCallback, session: AsyncSession):
    deleted_note = await notes_crud.delete(session, pk=callback_data.note_id)
    await callback.answer(f"Задача: {deleted_note.title} удалена!", show_alert=True)
