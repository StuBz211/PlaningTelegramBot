BUTTON_NOTE = 'Заметки'
BUTTON_TASK = 'Задачи'

start_menu = [
    BUTTON_NOTE,
    BUTTON_TASK
]

title_notes = {
        "Список покупок": "note_1",
        "Перечень расходников": "note_2",
        "Литература": "note_3",
        "Идеи": "note_4",
        "Прочее": "note_5"
}

text_notes = {
        "note_1": """
1. Хлеб
2. Молоко
3. Яйца"
4. Куриное филе""",
        "note_2": """1. Болты
2. Гайки
3. Уплотнители
4. Смазка
5. Тросик""",
        "note_3": """1. Терри Прачет - Цвет Волшебства
2. Макс Фрай - Магахонские лисы
""",
        "note_4": """1. Реализовать смену заметки
в одном сообщении
2. Реализовать редактирование списка
""",
        "note_5": """Ложиться спать пораньше"""
}

edit_notes = {
        "Редактировать": "edit_note",
        "Удалить": "del_note"
}

timezones_cis_russia = {
    "Europe (Kaliningrad, Chisinau, Kiev) UTC+2": 2,
    "Europe (Moscow, Minsk) UTC+3": 3,
    "Europe (Samara), Asia (Baku, Yerevan) UTC+4": 4,
    "Asia (Yekaterinburg, Dushanbe) UTC+5": 5,
    "Asia (Omsk, Bishkek, Qostanay) UTC+6": 6,
    "Asia (Krasnoyarsk) UTC+7": 7,
    "Asia (Irkutsk) UTC+8": 8,
    "Asia (Yakutsk) UTC+9": 9,
    "Asia (Vladivostok) UTC+10": 10,
    "Asia (Magadan) UTC+11": 11,
    "Asia (Kamchatka) UTC+12": 12,
    "Asia (Anadyr) UTC+13": 13      # TODO: Переписать инты на строковые кодировки <Asia/Yekaterinburg>
}

done_status_buttons = {
    False: "☑️",
    True: "✅"
}
