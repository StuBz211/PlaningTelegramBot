from enum import Enum

from aiogram import Router, F, types
from aiogram.filters.callback_data import CallbackData
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import tasks_crud
from app.keyboards import render_inline_keyboard, BUTTON_TASK


router = Router()

class Action(str, Enum):
    DETAIL = "task_detail"
    DONE = "task_done"
    REMOVE = "task_remove"
    RETURN = "task_return"

class TaskCallback(CallbackData, prefix="task"):
    action: Action
    task_id: int
    task_title: str


@router.message(F.text == BUTTON_TASK)
async def list_tasks(message: types.Message, session: AsyncSession):
    tasks = await tasks_crud.filter_by(session, user_id=message.from_user.id)
    # TODO Add prerender layer.
    tasks = {task.title: TaskCallback(action=Action.DETAIL, task_id=task.pk, task_title=task.title) for task in tasks}
    reply = render_inline_keyboard(tasks, 1, reply_mode=False)
    await message.answer("Задачи:", reply_markup=reply)


@router.callback_query(TaskCallback.filter(F.action == Action.DETAIL))
async def detail_tasks(callback: types.CallbackQuery, callback_data: TaskCallback, session: AsyncSession):
    task = await tasks_crud.get(session, pk=callback_data.task_id)

    task_key_map = {
        'Выполнить': TaskCallback(action=Action.DONE, task_id=task.pk, task_title=task.title),
         'Удалить': TaskCallback(action=Action.REMOVE, task_id=task.pk, task_title=task.title),
         "Назад": TaskCallback(action=Action.RETURN, task_id=task.pk, task_title=task.title),
    }
    reply_keyboard = render_inline_keyboard(task_key_map, row=3)
    await callback.message.answer(f"Задача {task.title}:", reply_markup=reply_keyboard)

@router.callback_query(TaskCallback.filter(F.action == Action.DONE))
async def done_task(callback: types.CallbackQuery, callback_data: TaskCallback, session: AsyncSession):
    await tasks_crud.update(session, pk=callback_data.task_id, is_done=True)
    await callback.answer(f"Задача: {callback_data.task_title} выполнена!", show_alert=True)



@router.callback_query(TaskCallback.filter(F.action == Action.REMOVE))
async def done_task(callback: types.CallbackQuery, callback_data: TaskCallback, session: AsyncSession):
    await tasks_crud.delete(session, pk=callback_data.task_id)
    await callback.answer(f"Задача: {callback_data.task_title} удалена!", show_alert=True)


@router.callback_query(TaskCallback.filter(F.action == Action.RETURN))
async def done_task(callback: types.CallbackQuery, callback_data: TaskCallback, session: AsyncSession):
    # TODO user FMS to "move" back from current state.
    await callback.answer(f"В разработке!", show_alert=True)