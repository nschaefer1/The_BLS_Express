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

        # Survey DB Structure
        paths =[
            'sql/cu/create_tables.sql',
            'sql/ap/create_tables.sql',
            'sql/su/create_tables.sql',
            'sql/cw/create_tables.sql'
        ]
        for path in paths:
            self.executescript(read_sql_file(path))

        # Initialization of the Indexes and dim seeders
        self.initialize_indexes()
        self.executescript(read_sql_file('sql/initial_dim_seeder.sql'))
        self.executescript(read_sql_file('sql/create_view.sql'))



        # Logging
        logging.info('Database class instantiated successfully and database configured')
        self.commit()

    def execute(self, query, params=None):
        try:
            if params:
                return self.cursor.execute(query, params).fetchall()
            return self.cursor.execute(query).fetchall()
        except Exception as e:
            self.conn.rollback()
            logging.exception('Execute failed, transaction rolled back.')
            raise
    
    def execute_one(self, query, params=None):
        try:
            if params:
                return self.cursor.execute(query, params).fetchone()
            return self.cursor.execute(query).fetchone()
        except Exception as e:
            self.conn.rollback()
            logging.exception('Execute failed, transaction rolled back.')
            raise

    def executemany(self, query, params):
        try: 
            val = params
            if isinstance(params, pd.DataFrame):
                val = [tuple(row) for row in val.itertuples(index=False, name=None)]
            self.cursor.executemany(query, val)
        except Exception as e:
            self.conn.rollback()
            logging.exception('Execute failed, transaction rolled back.')
            raise
    
    def executescript(self, query):
        try:
            self.cursor.executescript(query)
        except Exception as e:
            self.conn.rollback()
            logging.exception('Execute failed, transaction rolled back.')
            raise
        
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

    def initialize_indexes(self):
        index_definitions = [
            ("idx_ft_etl_etl_pk", "CREATE INDEX idx_ft_etl_etl_pk ON ft_etl(etl_pk);"),

            ("idx_ft_api_api_pk", "CREATE INDEX idx_ft_api_api_pk ON ft_api(api_pk);"),
            ("idx_ft_api_etl_transaction_pk", "CREATE INDEX idx_ft_api_etl_transaction_pk ON ft_api(etl_transaction_pk);"),

            ("idx_dim_survey_api_transaction_pk", "CREATE INDEX idx_dim_survey_api_transaction_pk ON dim_survey(api_transaction_pk);"),
            ("idx_dim_survey_etl_transaction_pk", "CREATE INDEX idx_dim_survey_etl_transaction_pk ON dim_survey(etl_transaction_pk);"),

            # CU Steps
            # Area 
            ("idx_cu_dim_area_survey_pk", "CREATE INDEX idx_cu_dim_area_survey_pk ON cu_dim_area(survey_pk);"),
            ("idx_cu_dim_area_etl_transaction_pk", "CREATE INDEX idx_cu_dim_area_etl_transaction_pk ON cu_dim_area(etl_transaction_pk);"),
            # Item
            ("idx_cu_dim_item_survey_pk", "CREATE INDEX idx_cu_dim_item_survey_pk ON cu_dim_item(survey_pk);"),
            ("idx_cu_dim_item_etl_transaction_pk", "CREATE INDEX idx_cu_dim_item_etl_transaction_pk ON cu_dim_item(etl_transaction_pk);"),
            # Series
            ("idx_cu_dim_series_area_code", "CREATE INDEX idx_cu_dim_series_area_code ON cu_dim_series(area_code);"),
            ("idx_cu_dim_series_item_code", "CREATE INDEX idx_cu_dim_series_item_code ON cu_dim_series(item_code);"),
            ("idx_cu_dim_series_survey_pk", "CREATE INDEX idx_cu_dim_series_survey_pk ON cu_dim_series(survey_pk);"),
            ("idx_cu_dim_series_etl_transaction_pk", "CREATE INDEX idx_cu_dim_series_etl_transaction_pk ON cu_dim_series(etl_transaction_pk);"),
            # FT
            ("idx_cu_ft_series_series_pk", "CREATE INDEX idx_cu_ft_series_series_pk ON cu_ft_series(series_pk);"),
            ("idx_cu_ft_series_api_transaction_pk", "CREATE INDEX idx_cu_ft_series_api_transaction_pk ON cu_ft_series(api_transaction_pk);"),
            ("idx_cu_ft_series_etl_transaction_pk", "CREATE INDEX idx_cu_ft_series_etl_transaction_pk ON cu_ft_series(etl_transaction_pk);"),
            ("idx_cu_ft_series_series_yr_mth", "CREATE INDEX idx_cu_ft_series_series_yr_mth ON cu_ft_series(series_pk, yr, mth);"),

            # AP Steps
            # Area 
            ("idx_ap_dim_area_survey_pk", "CREATE INDEX idx_ap_dim_area_survey_pk ON ap_dim_area(survey_pk);"),
            ("idx_ap_dim_area_etl_transaction_pk", "CREATE INDEX idx_ap_dim_area_etl_transaction_pk ON ap_dim_area(etl_transaction_pk);"),
            # Item
            ("idx_ap_dim_item_survey_pk", "CREATE INDEX idx_ap_dim_item_survey_pk ON ap_dim_item(survey_pk);"),
            ("idx_ap_dim_item_etl_transaction_pk", "CREATE INDEX idx_ap_dim_item_etl_transaction_pk ON ap_dim_item(etl_transaction_pk);"),
            # Series
            ("idx_ap_dim_series_area_code", "CREATE INDEX idx_ap_dim_series_area_code ON ap_dim_series(area_code);"),
            ("idx_ap_dim_series_item_code", "CREATE INDEX idx_ap_dim_series_item_code ON ap_dim_series(item_code);"),
            ("idx_ap_dim_series_survey_pk", "CREATE INDEX idx_ap_dim_series_survey_pk ON ap_dim_series(survey_pk);"),
            ("idx_ap_dim_series_etl_transaction_pk", "CREATE INDEX idx_ap_dim_series_etl_transaction_pk ON ap_dim_series(etl_transaction_pk);"),
            # FT
            ("idx_ap_ft_series_series_pk", "CREATE INDEX idx_ap_ft_series_series_pk ON ap_ft_series(series_pk);"),
            ("idx_ap_ft_series_api_transaction_pk", "CREATE INDEX idx_ap_ft_series_api_transaction_pk ON ap_ft_series(api_transaction_pk);"),
            ("idx_ap_ft_series_etl_transaction_pk", "CREATE INDEX idx_ap_ft_series_etl_transaction_pk ON ap_ft_series(etl_transaction_pk);"),
            ("idx_ap_ft_series_series_yr_mth", "CREATE INDEX idx_ap_ft_series_series_yr_mth ON ap_ft_series(series_pk, yr, mth);"),

            # CW Steps
            # Area 
            ("idx_su_dim_area_survey_pk", "CREATE INDEX idx_su_dim_area_survey_pk ON su_dim_area(survey_pk);"),
            ("idx_su_dim_area_etl_transaction_pk", "CREATE INDEX idx_su_dim_area_etl_transaction_pk ON su_dim_area(etl_transaction_pk);"),
            # Item
            ("idx_su_dim_item_survey_pk", "CREATE INDEX idx_su_dim_item_survey_pk ON su_dim_item(survey_pk);"),
            ("idx_su_dim_item_etl_transaction_pk", "CREATE INDEX idx_su_dim_item_etl_transaction_pk ON su_dim_item(etl_transaction_pk);"),
            # Series
            ("idx_su_dim_series_area_code", "CREATE INDEX idx_su_dim_series_area_code ON su_dim_series(area_code);"),
            ("idx_su_dim_series_item_code", "CREATE INDEX idx_su_dim_series_item_code ON su_dim_series(item_code);"),
            ("idx_su_dim_series_survey_pk", "CREATE INDEX idx_su_dim_series_survey_pk ON su_dim_series(survey_pk);"),
            ("idx_su_dim_series_etl_transaction_pk", "CREATE INDEX idx_su_dim_series_etl_transaction_pk ON su_dim_series(etl_transaction_pk);"),
            # FT
            ("idx_su_ft_series_series_pk", "CREATE INDEX idx_su_ft_series_series_pk ON su_ft_series(series_pk);"),
            ("idx_su_ft_series_api_transaction_pk", "CREATE INDEX idx_su_ft_series_api_transaction_pk ON su_ft_series(api_transaction_pk);"),
            ("idx_su_ft_series_etl_transaction_pk", "CREATE INDEX idx_su_ft_series_etl_transaction_pk ON su_ft_series(etl_transaction_pk);"),
            ("idx_su_ft_series_series_yr_mth", "CREATE INDEX idx_su_ft_series_series_yr_mth ON su_ft_series(series_pk, yr, mth);"),

            # cw Steps
            # Area 
            ("idx_cw_dim_area_cwrvey_pk", "CREATE INDEX idx_cw_dim_area_cwrvey_pk ON cw_dim_area(survey_pk);"),
            ("idx_cw_dim_area_etl_transaction_pk", "CREATE INDEX idx_cw_dim_area_etl_transaction_pk ON cw_dim_area(etl_transaction_pk);"),
            # Item
            ("idx_cw_dim_item_cwrvey_pk", "CREATE INDEX idx_cw_dim_item_cwrvey_pk ON cw_dim_item(survey_pk);"),
            ("idx_cw_dim_item_etl_transaction_pk", "CREATE INDEX idx_cw_dim_item_etl_transaction_pk ON cw_dim_item(etl_transaction_pk);"),
            # Series
            ("idx_cw_dim_series_area_code", "CREATE INDEX idx_cw_dim_series_area_code ON cw_dim_series(area_code);"),
            ("idx_cw_dim_series_item_code", "CREATE INDEX idx_cw_dim_series_item_code ON cw_dim_series(item_code);"),
            ("idx_cw_dim_series_cwrvey_pk", "CREATE INDEX idx_cw_dim_series_cwrvey_pk ON cw_dim_series(survey_pk);"),
            ("idx_cw_dim_series_etl_transaction_pk", "CREATE INDEX idx_cw_dim_series_etl_transaction_pk ON cw_dim_series(etl_transaction_pk);"),
            # FT
            ("idx_cw_ft_series_series_pk", "CREATE INDEX idx_cw_ft_series_series_pk ON cw_ft_series(series_pk);"),
            ("idx_cw_ft_series_api_transaction_pk", "CREATE INDEX idx_cw_ft_series_api_transaction_pk ON cw_ft_series(api_transaction_pk);"),
            ("idx_cw_ft_series_etl_transaction_pk", "CREATE INDEX idx_cw_ft_series_etl_transaction_pk ON cw_ft_series(etl_transaction_pk);"),
            ("idx_cw_ft_series_series_yr_mth", "CREATE INDEX idx_cw_ft_series_series_yr_mth ON cw_ft_series(series_pk, yr, mth);")
            
        ]       
        for index_name, ddl in index_definitions:
            try:
                self.cursor.execute(
                    "SELECT 1 FROM sqlite_master WHERE type='index' AND name=?;",
                    (index_name,)
                )
                if not self.cursor.fetchone():
                    self.cursor.execute(ddl)
                    self.conn.commit()
                    logging.info(f"Created index: {index_name}")
                else:
                    logging.debug(f"Index already exists: {index_name}")
            except Exception as e:
                self.conn.rollback()
                logging.exception(f"Failed to create index: {index_name}")
                raise



