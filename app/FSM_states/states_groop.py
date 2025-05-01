from aiogram.fsm.state import StatesGroup, State


class UserStates(StatesGroup):
    NOTE_SELECTED = State()
    TASK_SELECTED = State()
