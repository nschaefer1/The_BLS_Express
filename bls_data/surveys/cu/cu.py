import pandas as pd
import numpy as np

from utils.dump_control import lol_dumping
from utils.db_helper import open_conn, timestamp_outside_window, process_etl_table
from utils.sql_control import read_sql_file

def etl_call_cu():

    ####################################################################################################
    # Variable Loads
    ####################################################################################################
    desc = 'cu_variable_load'
    with open_conn() as conn:
        ####################################################################################################
        # Grab Survey ID
        ####################################################################################################
        cursor = conn.cursor()
        cursor.execute(read_sql_file('sql/survey_pk.sql'), ('CU',))
        survey_id = cursor.fetchone()[0]

        ####################################################################################################
        # Check to see if we already did an ETL this month
        ####################################################################################################
        cursor.execute(read_sql_file('sql/check_etl_load.sql'), (desc,))
        ts = cursor.fetchone()[0]
        if (ts is None) or (ts and timestamp_outside_window(ts)):
            
            ####################################################################################################
            # Area Code ETL
            ####################################################################################################
            data = pd.read_csv('bls_data/surveys/cu/dumps/area.txt', delimiter='\t')
            data = data[['area_code', 'area_name']]
            process_etl_table(
                data,
                'sql/cu/seed_area.sql',
                'bls_data/new_records/cu_dim_area.csv',
                cursor,
                survey_id
            )
        
            ####################################################################################################
            # Base Code ETL
            ####################################################################################################
            data = pd.read_csv('bls_data/surveys/cu/dumps/base.txt', delimiter='\t')
            data = data[['base_code', 'base_name']]
            process_etl_table(
                data,
                'sql/cu/seed_base.sql',
                'bls_data/new_records/cu_dim_base.csv',
                cursor,
                survey_id
            )

            ####################################################################################################
            # Item Code ETL
            ####################################################################################################
            data = pd.read_csv('bls_data/surveys/cu/dumps/item.txt', delimiter='\t')
            data = data[['item_code', 'item_name']]
            process_etl_table(
                data,
                'sql/cu/seed_item.sql',
                'bls_data/new_records/cu_dim_item.csv',
                cursor,
                survey_id
            )
            
            ####################################################################################################
            # Periodicity ETL
            ####################################################################################################
            data = pd.read_csv('bls_data/surveys/cu/dumps/periodicity.txt', delimiter='\t')
            data = data[['periodicity_code', 'periodicity_name']]
            process_etl_table(
                data,
                'sql/cu/seed_periodicity.sql',
                'bls_data/new_records/cu_dim_periodicity.csv',
                cursor,
                survey_id
            )

            ####################################################################################################
            # Seasonal ETL
            ####################################################################################################
            data = pd.read_csv('bls_data/surveys/cu/dumps/seasonal.txt', delimiter='\t')
            data = data[['seasonal_code', 'seasonal_text']]
            process_etl_table(
                data,
                'sql/cu/seed_seasonal.sql',
                'bls_data/new_records/cu_dim_seasonal.csv',
                cursor,
                survey_id
            )

            ####################################################################################################
            # Update ETL Loading
            ####################################################################################################

            cursor.execute(read_sql_file('sql/insert_etl_load.sql'), (desc,))


    ####################################################################################################
    # Variable Loads
    ####################################################################################################
    desc = 'cu_series_load'
    with open_conn() as conn:
        ####################################################################################################
        # Grab Survey ID
        ####################################################################################################
        cursor = conn.cursor()
        cursor.execute(read_sql_file('sql/survey_pk.sql'), ('CU',))
        survey_id = cursor.fetchone()[0]

        ####################################################################################################
        # Check to see if we already did an ETL this month
        ####################################################################################################
        cursor.execute(read_sql_file('sql/check_etl_load.sql'), (desc,))
        ts = cursor.fetchone()[0]
        if (ts is None) or (ts and timestamp_outside_window(ts)):
            
            ####################################################################################################
            # Unique Series ETL
            ####################################################################################################
            data = pd.read_csv('bls_data/surveys/cu/dumps/series.txt', delimiter='\t')
            data.columns = data.columns.str.strip()
            data = data[['series_id', 'seasonal', 'periodicity_code', 'area_code', 'item_code', 'base_code', 'series_title', 'end_year', 'end_period']]
            process_etl_table(
                data,
                'sql/cu/seed_series.sql',
                'bls_data/new_records/cu_series.csv',
                cursor,
                survey_id
            )

            cursor.execute(read_sql_file('sql/cu/series_check.sql'))
            returned = cursor.fetchall()
            if returned:
                lol_dumping(returned, 'bls_data/stale_records.csv')

            ####################################################################################################
            # Update ETL Loading
            ####################################################################################################

            cursor.execute(read_sql_file('sql/insert_etl_load.sql'), (desc,))



