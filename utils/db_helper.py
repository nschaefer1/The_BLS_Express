import sqlite3 as sql
from datetime import datetime, date

def open_conn(db_path = 'database.db'):
    return sql.connect(db_path)


def timestamp_outside_window(ts):
    if isinstance(ts, str):
        ts = datetime.fromisoformat(ts)

    today = date.today()
    year, month = today.year, today.month

    # determine current window
    if today.day >= 20:
        window_start = date(year, month, 20)
    else:
        if month == 1:
            window_start = date(year-1, 12, 20)
        else:
            window_start = date(year, month, 20)
    
    if window_start.month == 12:
        window_end = date(window_start.year + 1, 1, 20)
    else:
        window_end = date(window_start.year, window_start.month + 1, 20)
    
    return not (window_start <= ts.date() < window_end)
