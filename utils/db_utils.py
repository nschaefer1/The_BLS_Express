import logging
from utils.date_utils import get_current_time, get_today_as_int, get_curr_window_bounds


#################################################################
# ETL Step Helper Class
#################################################################

class ETLStepRunner:

    def __init__(self, cursor, etl_desc, api_desc = None):
        self.cursor = cursor
        self.etl_desc = etl_desc
        self.api_desc = api_desc

        self.etl_pk = self.get_etl_pk()
        if self.api_desc is not None:
            self.api_pk = self.get_api_pk()

        self.active = self.check_etl_status() and self.check_window() # returns TRUE if the ETL step is active and within acceptable update window

        self.etl_transaction_pk = None      # These are starting values, the dev should know when they can grab these
        self.api_transaction_pk = None      # This changes w/ each API request logged 

    def get_etl_pk(self):
        sql_query = 'select etl_pk from dim_etl where trim(etl_desc) = ?;'
        self.cursor.execute(sql_query, (self.etl_desc,))
        return self.cursor.fetchone()[0]

    def check_etl_status(self):
        sql_query = 'select active_ind from dim_etl where etl_pk = ?;'
        self.cursor.execute(sql_query, (self.etl_pk,))
        return self.cursor.fetchone()[0] == 1

    def get_last_etl_load(self):
        sql_query = 'select max(load_date) from ft_etl where etl_pk = ? and success_ind;'
        self.cursor.execute(sql_query, (self.etl_pk,))
        return self.cursor.fetchone()[0]
    
    def check_window(self):
        lower_bound, _ = get_curr_window_bounds(as_int=True)
        if self.get_last_etl_load() is None:
            return True
        return lower_bound >= self.get_last_etl_load()

    def __enter__(self):
        if self.active:
            logging.info(f'Starting ETL process for ETL step [{self.etl_pk}] PK')
            self.etl_transaction_pk = self.log_etl_start()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.active and exc_type is None:
            logging.info(f'Exiting ETL process for ETL step [{self.etl_pk}] PK')
            self.log_etl_end()
        else:
            logging.exception(f'ETL process for ETL step [{self.etl_pk}] exception raised and failed')

    def log_etl_start(self):
        sql_query = 'insert into ft_etl (etl_pk, load_date, start_time) values (?, ?, ?) returning etl_transaction_pk;'
        self.cursor.execute(sql_query, (self.etl_pk, get_today_as_int(), get_current_time()))
        etl_transaction_pk = self.cursor.fetchone()[0]
        self.cursor.connection.commit()
        return etl_transaction_pk

    def log_etl_end(self):
        sql_query = 'update ft_etl set end_time = ?, success_ind = 1 where etl_transaction_pk = ?;'
        self.cursor.execute(sql_query, (get_current_time(), self.etl_transaction_pk))
        self.cursor.connection.commit()
        return
    
    def get_api_pk(self):
        sql_query = 'select api_pk from dim_api where trim(api_desc) = ?;'
        self.cursor.execute(sql_query, (self.api_desc,))
        return self.cursor.fetchone()[0]

    # Called by dev to ensure the api doesn't hit limit, otherwise, raises; should be inserted in loops
    def check_limits(self, request_date=None):
        sql_query = "select limit_type, limit_amount from dim_api where api_pk = ?;"
        self.cursor.execute(sql_query, (self.api_pk,))
        limit_type, limit_amount = self.cursor.fetchone()

        # Will need to add conditions if any other API you pull from doesn't have DAY limits (hours, minutes, etc.)
        sql_query = "select count(*) from ft_api where api_pk = ? and request_date = ?;"
        if request_date is None:
            request_date = get_today_as_int()
        self.cursor.execute(sql_query, (self.api_pk, request_date))
        req = self.cursor.fetchone()[0]

        if req >= limit_amount:
            logging.warning(f'{self.api_desc} API Limit hit: {req}/{limit_amount}')
            raise Exception(f'{self.api_desc} API request limit reached, halting')
        else:
            return True
    
    # Logs the api request and response code
    def log_api_request(self, res):
        sql_query = '''insert into ft_api (api_pk, etl_transaction_pk, request_date, response_code) values (?,?,?,?) returning api_transaction_pk;'''
        self.cursor.execute(sql_query, (self.api_pk, self.etl_transaction_pk, get_today_as_int(), res))
        self.api_transaction_pk = self.cursor.fetchone()[0]
        self.cursor.connection.commit()


#################################################################
# API specific
#################################################################

def get_dim_api_record(cursor, api_pk):
    sql_query = 'select * from dim_api where api_pk = ?;'
    cursor.execute(sql_query, (api_pk,))
    return cursor.fetchone()    # Returns the entire tuple

def get_survey_pk(cursor, survey_abb):
    sql_query = 'select survey_pk from dim_survey where trim(survey_abb) = ?;'
    cursor.execute(sql_query, (survey_abb,))
    return cursor.fetchone()[0]

def get_eligible_series(cursor, survey_pk, date_limit:int = None):
    if date_limit is None:
        date_limit, _ = get_curr_window_bounds(as_int=True)
    sql_query = 'select series_id from v_active_series where survey_pk = ? and (last_successful_update < ? or last_successful_update is null);'
    cursor.execute(sql_query, (survey_pk, date_limit))
    items = cursor.fetchall()
    return [x[0] for x in items]

def get_series_pk(cursor, table, series_id):
    sql_query = f'select series_pk from {table} where trim(series_id) = ?;'
    cursor.execute(sql_query, (series_id,))
    result = cursor.fetchone()
    return result[0] if result else None

def update_to_mark_updated(cursor, table, update_date, series_pk):
    sql_query = f'update {table} set last_successful_update = ? where series_pk = ?;'
    cursor.execute(sql_query, (update_date, series_pk))

def update_to_mark_error(cursor, table, reason, series_pk):
    sql_query = f'update {table} set active_ind = 0, inactive_reason = ? where series_pk = ?;'
    cursor.execute(sql_query, (reason, series_pk))