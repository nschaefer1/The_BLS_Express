import sqlite3 as sql
import os
import pandas as pd
import logging


#################################################################
# Custom Modules
#################################################################
from utils.sql_utils import read_sql_file
from utils.date_utils import get_today_as_int


#################################################################
# Database Manager Class
#################################################################

class DatabaseManager:

    db_path = 'database.db'

    def __init__(self):
        self.conn = sql.connect(self.db_path)
        self.cursor = self.conn.cursor()

        # Database Structure
        self.executescript(read_sql_file('sql/create_dim.sql'))
        self.executescript(read_sql_file('sql/create_ft.sql'))
        self.executescript(read_sql_file('sql/schema_script.sql'))
        self.executescript(read_sql_file('sql/initial_dim_seeder.sql'))
        logging.info('Database class instantiated successfully and database configured')
        self.commit()

    def execute(self, query, params=None):
        if params:
            return self.cursor.execute(query, params).fetchall()
        return self.cursor.execute(query).fetchall()
    
    def execute_one(self, query, params=None):
        if params:
            return self.cursor.execute(query, params).fetchone()
        return self.cursor.execute(query).fetchone()

    def executemany(self, query, params):
        val = params
        if isinstance(params, pd.DataFrame):
            val = [tuple(row) for row in val.itertuples(index=False, name=None)]
        self.cursor.executemany(query, val)
    
    def executescript(self, query):
        self.cursor.executescript(query)
        
    def close(self):
        logging.info('Database connection closing')
        self.conn.close()

    def commit(self):
        logging.info('Database commit called')
        self.conn.commit()

    def delete_db(self):
        logging.error('Delete database called')
        if os.path.exists(self.db_path):
            os.remove(self.db_path)




