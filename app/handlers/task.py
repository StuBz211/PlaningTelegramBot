from enum import Enum
from datetime import datetime, timedelta

from aiogram import Router, F, types, Bot
from aiogram.filters.callback_data import CallbackData
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import tasks_crud, users_crud
from app.keyboards import render_inline_keyboard, BUTTON_TASK
from app.keyboards.buttons import done_status_buttons
from app import utils

router = Router()


class Action(str, Enum):
    DETAIL = "task_detail"
    DONE = "task_done"
    REMOVE = "task_remove"
    RETURN = "task_return"


class TaskCallback(CallbackData, prefix="task"):
    action: Action
    task_id: int


@router.message(F.text == BUTTON_TASK)
async def list_tasks(message: types.Message, bot: Bot, session: AsyncSession):
    tasks = await tasks_crud.filter_by(session, user_id=message.from_user.id)
    # TODO Add prerender layer.
    tasks = {task.title + done_status_buttons[task.is_done]: TaskCallback(action=Action.DETAIL, task_id=task.pk) for task in tasks}
    reply = render_inline_keyboard(tasks, 1, reply_mode=False)
    await utils.message_cleaner(bot, message.from_user.id, message.message_id)
    await message.answer("-"*30,
                         reply_markup=render_inline_keyboard(["Меню"], reply_mode=True))
    await message.answer("Задачи:", reply_markup=reply)


@router.callback_query(TaskCallback.filter(F.action == Action.DETAIL))
async def detail_tasks(callback: types.CallbackQuery, callback_data: TaskCallback, session: AsyncSession):
    task = await tasks_crud.get(session, pk=callback_data.task_id)
    user = await users_crud.get(session, user_id=callback.from_user.id)
    tz = timedelta(hours=int(user.timezone.split("+")[1]))
    # TODO: Определиться с форматом хранения таймзоны

    task_key_map = {
        'Удалить': TaskCallback(action=Action.REMOVE, task_id=task.pk),
        "Изменить": TaskCallback(action=Action.RETURN, task_id=task.pk),
        # TODO: Предлагаю "Изменить" при изменении задачи ее статус будет меняться на "не выполнена"
        # тут кстати баг с редактированием записи будет актуален, т.к. задача перемещается в низ списка
    }
    not_done_task_key = {'Выполнить': TaskCallback(action=Action.DONE, task_id=task.pk)}
    if task.is_done:
        render_keyboard = task_key_map
    else:
        render_keyboard = not_done_task_key | task_key_map
    reply_keyboard = render_inline_keyboard(render_keyboard, row=2)
    await callback.message.answer(
        f"Задача {task.title} {done_status_buttons[task.is_done]}\n"
        f"{task.description}\n"
        f"Создана: {datetime.strftime(task.created_at + tz, "%d/%m/%Y %H:%M:%S")}\n"
        f"Запланирована: {datetime.strftime(task.due_date, "%d/%m/%Y %H:%M:%S")}", reply_markup=reply_keyboard)


@router.callback_query(TaskCallback.filter(F.action == Action.DONE))
async def done_task(callback: types.CallbackQuery, callback_data: TaskCallback, session: AsyncSession):
    task = await tasks_crud.update(session, pk=callback_data.task_id, is_done=True)
    await callback.answer(f"Задача: {task.title} выполнена!", show_alert=True)


@router.callback_query(TaskCallback.filter(F.action == Action.REMOVE))
async def done_task(callback: types.CallbackQuery, callback_data: TaskCallback, session: AsyncSession):
    deleted_task = await tasks_crud.delete(session, pk=callback_data.task_id)
    await callback.answer(f"Задача: {deleted_task.title} удалена!", show_alert=True)


@router.callback_query(TaskCallback.filter(F.action == Action.RETURN))
async def done_task(callback: types.CallbackQuery, callback_data: TaskCallback, session: AsyncSession):
    # TODO user FMS to "move" back from current state.
    await callback.answer(f"В разработке!", show_alert=True)
