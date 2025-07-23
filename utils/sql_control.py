import sqlite3 as sql

def read_sql_file(path):
    try:
        with open(path, 'r') as f:
            return f.read()
    except (FileExistsError, FileNotFoundError) as e:
        print(f'Reading SQL Error: {e}')
        raise
