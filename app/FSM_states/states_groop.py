from aiogram.fsm.state import StatesGroup, State


class MenuState(StatesGroup):
    NOTE_SELECTED = State()
    TASK_SELECTED = State()


class NoteState(StatesGroup):
    EDIT_NOTE = State()
