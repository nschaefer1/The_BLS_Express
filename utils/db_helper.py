import sqlite3 as sql

def open_conn(db_path = 'database.db'):
    return sql.connect(db_path)

def survey_url_base(survey_abb):
    with open_conn() as conn:
        cursor = conn.cursor()
        cursor.execute('select survey_series_url from dim_survey where survey_abb = ?;', (survey_abb,))
        return cursor.fetchone()[0]

