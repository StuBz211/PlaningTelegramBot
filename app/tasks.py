from app.db.crud import tasks_crud
from app import templates


class Reminder:
    def __init__(self, bot, session_pool):
        self._bot = bot
        self._session_pool = session_pool

    async def collect_tasks(self):
        async with self._session_pool() as session:
            return await tasks_crud.select_reminding_tasks(session)

    async def _mark_tasks_as_done(self, tasks):
        async with self._session_pool() as session:
            await tasks_crud.mark_tasks_as_done(session, tasks)

    async def _send_notification(self, task):
        await self._bot.send_message(task.user_id, templates.TASK_REMIND.no_date(task.title).message)
        await self._bot.send_sticker(task.user_id,
                                     sticker=templates.TASK_REMIND.sticker)

    async def remind(self):
        tasks = await self.collect_tasks()
        # TODO how to execute it atomic?
        for task in tasks:
            await self._send_notification(task)
        await self._mark_tasks_as_done(tasks)
