from aiogram import Bot, types
import aiogram.exceptions


async def message_cleaner(bot: Bot, chat_id: int, message_id: int, count=100, hard=False) -> None:
    for i in range(count):
        try:
            await Bot.delete_message(bot, chat_id, message_id - (i + 1))
        except aiogram.exceptions.TelegramBadRequest as ex:
            print(ex)
            if not hard:
                break
