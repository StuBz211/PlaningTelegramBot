import logging

from aiogram.exceptions import TelegramAPIError

from app import templates
from app.db.crud import tasks_crud

log = logging.getLogger(__name__)


class Reminder:
    def __init__(self, bot, session_pool):
        self._bot = bot
        self._session_pool = session_pool

    async def collect_tasks(self):
        async with self._session_pool() as session:
            return await tasks_crud.select_reminding_tasks(session)

    async def remind(self):
        for task in await self.collect_tasks():
            try:
                await self._bot.send_message(
                    task.user_id, templates.TASK_REMIND.no_date(task.title).message
                )
            except TelegramAPIError:
                log.warning("Reminder delivery failed for task %s", task.pk)
                continue

            # A decorative sticker failure must not trigger another text message.
            async with self._session_pool() as session:
                await tasks_crud.mark_tasks_as_done(session, [task])
            try:
                await self._bot.send_sticker(task.user_id, sticker=templates.TASK_REMIND.sticker)
            except TelegramAPIError:
                log.warning("Sticker delivery failed for task %s", task.pk)
