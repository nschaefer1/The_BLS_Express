import sqlite3 as sql
from datetime import datetime, date

from utils.dump_control import lol_dumping
from utils.sql_control import read_sql_file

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


def process_etl_table(data, seed_path, dump_path, cursor, survey_id):
    data = [tuple(tup) for tup in data.itertuples(index=False, name=None)]

    inserted_rows = []  # Create a empty list which will input in new records
    for tup in data:
        # Seed the
        sql_query = read_sql_file(seed_path)
        cursor.execute(sql_query, tup + (survey_id,))
        row = cursor.fetchone()
        if row:
            inserted_rows.append(row)
    
    # Deposit the rows in a file incase we need to review later
    if inserted_rows:
        lol_dumping(inserted_rows, dump_path)