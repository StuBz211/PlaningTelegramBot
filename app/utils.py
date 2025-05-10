from datetime import datetime, timedelta
import re

from aiogram import Bot
import aiogram.exceptions


async def message_cleaner(bot: Bot, chat_id: int, message_id: int, count=100, hard=False) -> None:
    for i in range(count):
        try:
            await Bot.delete_message(bot, chat_id, message_id - (i + 1))
        except aiogram.exceptions.TelegramBadRequest as ex:
            print(ex)
            if not hard:
                break


def handle_message(msg) -> dict:
    # TODO works bad, need datetime parser. require refactor!
    pattern = re.compile(r'(?P<title>[A-я\s]+)\s(?P<due_date>[\w\.в:\s]*)')
    match = pattern.search(msg)
    if match:
        groups = match.groupdict()
        due_date = datetime.now() + timedelta(hours=1)
        return {'is_note': False, 'is_task': True, 'title': groups['title'], 'due_date': due_date}
    return {'is_note': True, 'is_task': False, 'title': msg}