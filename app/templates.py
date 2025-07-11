from app.utils import AnswerData

START = AnswerData(
    message="""
Привет! Я — твой помощник для управления заметками и задачами.

Отправляй сообщения в таком формате:

Для задач: <название> <время> (время указывай в любом удобном формате)

Для заметок: <название> (без времени)

Описание всегда пишется на следующей строке.

Если в сообщении есть время — это задача, без времени — заметка. Формат важен для правильной работы бота. Начнём?

/help - для дополнительной информации и примеров сообщений
""",
    sticker="CAACAgIAAxkBAAEO5jJob1_3G2cc_WRcQJ-6DQmR4rTD_QACfCYAAoaYoUtf-9pPliWUgTYE"
)

HELP = AnswerData(
    message="""
Команды бота:

/timezone — для смены часового пояса
/examples — больше примеров корректных сообщений

Примеры сообщений:

Задачи:

Встреча 15:00
Обсудить проект с командой

Отправить отчет завтра в 10:00
Подготовить и отправить финансовый отчет

Заметки:

Идея для статьи
Написать про новые технологии в IT

Покупки
Купить кофе и молоко

Формат важен для корректной работы бота: если есть время — это задача, если нет — заметка. Описание всегда на следующей строке.
"""
)

EXAMPLES = AnswerData(
    message="""
Примеры сообщений:
"""
)

TIMEZONE = AnswerData(
    message="""
"Выберите часовой пояс для верного отображения времени:"
"""
)

MENU = AnswerData(
    message="Выберите раздел:"
)

TASK_INIT = AnswerData(
    message="Задача {}\nзапланирована на {}",
    sticker="CAACAgIAAxkBAAEO5AZobg7DQiKTBGWDIH5_fw9mAcAPQgAC-ycAArMToUtUdtUAAcSZoBU2BA"
)

NOTE_INIT = AnswerData(
    message="Заметка {} создана",
    sticker="CAACAgIAAxkBAAEO5Ahobg726GIbjB509FPyX7WzcnwpMwACiCQAAlvkmUu0WJLJGZKlETYE"
)

TASK_REMIND = AnswerData(
    message="Напоминание о: `{}`",
    sticker="CAACAgIAAxkBAAEO5Apobg8UzU6li_9tyBn3axG_uQhyQAACfywAAtvCoEv5MdfgB-jI9DYE"
)
