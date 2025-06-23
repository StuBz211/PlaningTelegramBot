import pytest

from datetime import datetime, timedelta

from app.utils import parse_user_datetime
from app.tests.utils import date_constructor


@pytest.mark.parametrize(
    'text, expected_delta', [
        ("Напомнить 5 секунд", timedelta(seconds=5)),
        ("Напомнить через 20 минут",  timedelta(minutes=20)),
        ("Напомнить через 320 минут",  timedelta(minutes=320)),
        ("Напомнить через 1 час 40 минут",  timedelta(hours=1, minutes=40)),
        ("Уведомление завтра",  timedelta(days=1)),
        ("Отключить послезавтра",  timedelta(days=2)),
    ]
)
def test_related_extraction(text, expected_delta):
    # .replace(microsecond=0) to ignore microseconds.
    assert parse_user_datetime(text, "Asia/Yekaterinburg").replace(microsecond=0) == (datetime.now() + expected_delta).replace(microsecond=0)



@pytest.mark.parametrize(
    'text, date_dict', [
        ("Поход к врачу 15 сентября в 15:43", dict(next_year=True, month=9, day=15, hour=15, minute=43)),
        ("Проверить счетчики 05 мая в 12:48", dict(next_year=True, month=5, day=5, hour=12, minute=48)),
        #("12:15 собрание", dict(next_day=True, hour=12, minute=15)),
        ("собрание 12:15 ", dict(next_day=True, hour=12, minute=15)),
    ]
)
def test_simple_extraction(text, date_dict):
    extracted_date = parse_user_datetime(text, "Asia/Yekaterinburg")
    expected_date = date_constructor(**date_dict)
    assert extracted_date == expected_date
