from app import utils


class AnswerTemplate:

    def __init__(self, message: str = None, sticker: str = None) -> None:
        self._message = message
        self._sticker = sticker

    @property
    def sticker(self):
        return self._sticker

    @property
    def message(self):
        return self._message

    def with_date(self, data, user):
        due_date_for_message = utils.convert_dt_to_tz(data.due_date, user.timezone)
        answer_template = AnswerTemplate(
            message=self._message.format(data.title, utils.format_date(due_date_for_message)),
            sticker=self._sticker
        )

        return answer_template

    def no_date(self, data):
        answer_template = AnswerTemplate(
            message=self._message.format(data),
            sticker=self._sticker
        )
        return answer_template

    def __repr__(self) -> str:
        return f"AnswerData(answer='{self.message}', sticker='{self.sticker}'"


START = AnswerTemplate(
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

HELP = AnswerTemplate(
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

EXAMPLES = AnswerTemplate(
    message="""
Примеры добавления задач:
- `Напомнить через 5 секунд`
- `Напомнить через 10 минут`
- `Напомнить через 1 час 40 минут`
- `Уведомление завтра` — уведомление сработает завтра в то же время
- `Отключить послезавтра` — уведомление сработает послезавтра в то же время
- `Поход к врачу 15 сентября в 15:43` (уведомит в указанную дату и время)
- `12:15 собрание` (уведомит сегодня или завтра в 12:15)

!Важно! Извлечение даты происходит в будущем.
Если указанное время уже прошло, уведомление сработает в следующий день, месяц и год.

Примеры добавления заметок:
- `Купить хлеб, молоко, масло`
- `Съесть мягкие французские булочки и выпить чаю`

Всё, что невозможно определить как задачу с временем, будет добавлено как заметка.
"""
)

TIMEZONE_CHOICE = AnswerTemplate(
    message="Выберите часовой пояс для верного отображения времени:"
)

TIMEZONE_APPLICATION = AnswerTemplate(
    message="Выбранный часовой пояс:\n{}"
)

MENU = AnswerTemplate(
    message="Выберите раздел:"
)

TASK_INIT = AnswerTemplate(
    message="Задача {}\nзапланирована на {}",
    sticker="CAACAgIAAxkBAAEO5AZobg7DQiKTBGWDIH5_fw9mAcAPQgAC-ycAArMToUtUdtUAAcSZoBU2BA"
)

NOTE_INIT = AnswerTemplate(
    message="Заметка {} создана",
    sticker="CAACAgIAAxkBAAEO5Ahobg726GIbjB509FPyX7WzcnwpMwACiCQAAlvkmUu0WJLJGZKlETYE"
)

TASK_REMIND = AnswerTemplate(
    message="Напоминание о: `{}`",
    sticker="CAACAgIAAxkBAAEO5Apobg8UzU6li_9tyBn3axG_uQhyQAACfywAAtvCoEv5MdfgB-jI9DYE"
)
