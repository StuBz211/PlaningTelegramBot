import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock, patch

from aiogram.exceptions import TelegramNetworkError
from aiogram.methods import SendMessage

from app.tasks import Reminder


def test_failed_message_stays_pending_and_sticker_failure_does_not_repeat_text():
    bot = AsyncMock()
    pool = MagicMock()
    failed = SimpleNamespace(pk=1, user_id=10, title="First")
    delivered = SimpleNamespace(pk=2, user_id=20, title="Second")
    reminder = Reminder(bot, pool)
    reminder.collect_tasks = AsyncMock(return_value=[failed, delivered])
    error = TelegramNetworkError(method=SendMessage(chat_id=10, text="test"), message="offline")
    bot.send_message.side_effect = [error, None]
    bot.send_sticker.side_effect = error
    with patch("app.tasks.tasks_crud.mark_tasks_as_done", new_callable=AsyncMock) as done:
        asyncio.run(reminder.remind())
        assert bot.send_message.await_count == 2
        done.assert_awaited_once()
        assert done.await_args.args[1] == [delivered]
        assert bot.send_sticker.await_count == 1
