import datetime


def date_constructor(next_year=False, next_day=False, **kwargs):
    now = datetime.datetime.now(datetime.UTC)

    # ignore seconds and microseconds
    new_date = now.replace(**kwargs, second=0, microsecond=0)
    if now > new_date:
        if next_day:
            new_date = new_date + datetime.timedelta(days=1)
        if next_year:
            new_date = new_date.replace(year=now.year + 1)
    return new_date
