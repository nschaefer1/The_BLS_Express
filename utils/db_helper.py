import sqlite3 as sql

def open_conn(db_path = 'database.db'):
    return sql.connect(db_path)

