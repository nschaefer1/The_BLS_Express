import sqlite3 as sql

def read_sql_file(path):
    with open(path, 'r') as f:
        return f.read()
