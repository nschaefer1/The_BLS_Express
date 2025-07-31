import logging
from utils.date_utils import get_current_time, get_today_as_int


#################################################################
# ETL Step Related
#################################################################

class ETL_Step:

    def __init__(self, cursor, etl_desc):
        self.cursor = cursor
        self.etl_desc = etl_desc
        self.etl_pk = self.get_etl_pk()
        self.active = self.check_etl_status() # returns TRUE if the ETL step is active in the DB
        self.last_load_date = self.get_last_etl_load()
        self.etl_transaction_pk = None

    def get_etl_pk(self):
        sql_query = 'select etl_pk from dim_etl where trim(etl_desc) = ?;'
        self.cursor.execute_one(sql_query, (self.etl_desc,))
        return self.cursor.fetchone()[0]

    def check_etl_status(self):
        sql_query = 'select active_ind from dim_etl where etl_pk = ?;'
        self.cursor.execute_one(sql_query, (self.etl_pk,))
        return self.cursor.fetchone()[0] == 1

    def get_last_etl_load(self):
        sql_query = 'select max(load_date) from ft_etl where etl_pk = ?;'
        self.cursor.execute_one(sql_query, (self.etl_pk,))
        return self.cursor.fetchone()[0]

    def __enter__(self):
        if self.active:
            logging.info(f'Starting ETL process for ETL step [{self.etl_pk}] PK')
            self.etl_transaction_pk = self.log_etl_start()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.active:
            logging.info(f'Exiting ETL process for ETL step [{self.etl_pk}] PK')
            self.log_etl_end()

    def log_etl_start(self):
        sql_query = 'insert into ft_etl (etl_pk, load_date, start_time) values (?, ?, ?) returning etl_transaction_pk;'
        self.cursor.execute_one(sql_query, (self.etl_pk, get_today_as_int(), get_current_time()))
        etl_transaction_pk = self.cursor.fetchone()[0]
        return etl_transaction_pk

    def log_etl_end(self):
        sql_query = 'update ft_etl set end_time = ? where etl_transaction_pk = ?;'
        self.cursor.execute_one(sql_query, (get_current_time(), self.etl_transaction_pk))
        return

#################################################################
# API related
#################################################################
def get_api_pk(cursor, api_desc):
    sql_query = 'select api_pk from dim_api where trim(api_desc) = ?;'
    cursor.execute_one(sql_query, (api_desc,))
    return cursor.fetchone()[0]

def get_dim_api_record(cursor, api_pk):
    sql_query = 'select * from dim_api where api_pk = ?;'
    cursor.execute_one(sql_query, (api_pk,))
    return cursor.fetchone()    # Returns the entire tuple

def log_api_request(cursor, parameters:tuple):
    sql_query = '''insert into ft_api (api_pk, etl_transaction_pk, request_date, response_code) values (?,?,?,?)'''
    cursor.execute(sql_query, parameters)
    return cursor.fetchall()
    
