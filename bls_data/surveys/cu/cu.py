import pandas as pd
import numpy as np
import json
import requests
from datetime import date

from utils.dump_control import lol_dumping, write_txt_list, read_txt, write_json
from utils.db_helper import open_conn, timestamp_outside_window, process_etl_table, current_window_bounds, today_bounds
from utils.sql_control import read_sql_file
from utils.api_helper import check_limits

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
            print('Variables Loaded')


    ####################################################################################################
    # Series Loads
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
            print('Series Loaded')



    ####################################################################################################
    # Series Pulls and ETL
    ####################################################################################################
    api_pull = ('cu_batch', 0)
    etl_load = ('cu_series_batch',)

    with open_conn() as conn:
        ####################################################################################################
        # Connection Setup
        ####################################################################################################
        cursor = conn.cursor()

        # Grab the start and end date in the current acceptable window
        start, end = current_window_bounds()

        # Execute the query and output the "eligible for update" series IDs
        cursor.execute(read_sql_file('sql/cu/get_series_to_update.sql'), (start,))
        series_ids = [row[0] for row in cursor.fetchall()]

        ####################################################################################################
        # Begin Pulls and ETL
        ####################################################################################################
        failed_series = []
        for i in range(0, len(series_ids), 50):
            # Batches of 50
            batch = series_ids[i:i+50]

            # Check how many pulls to the API we've done today
            if check_limits(cursor):
                raise Exception('API Limit Reached - Halting ETL')
        
            # Pull & GET Request
            url = 'https://api.bls.gov/publicAPI/v2/timeseries/data/'
            headers = {
                'Content-type': 'application/json'
            }
            data = {
                'seriesid': batch,
                'startyear': date.today().year - 15,
                'endyear': date.today().year,
                'registrationkey': read_txt('secret/keys.txt')
            }
            response = requests.post(url, data=json.dumps(data), headers=headers)
            result = response.json()

            # Record the API pull
            cursor.execute(read_sql_file('sql/insert_api_pull.sql'), api_pull)
            conn.commit()   # Commiting after we update the api pull request to ensure we count it

            # Check the statuc of the pull
            if not response.ok:
                failed_series.extend(batch)
                continue # continue to the next iteration if we fail

            # Filter the resulting JSON and begin loading
            result = result['Results']['series']
            for series in result:
                rows = []   # List that will be iterated over for the insert statement
                sid = series['seriesID']
                # Grab the primary key for the series ID lookup here
                cursor.execute('select series_id from cu_dim_series where trim(full_series_id)=?;', (sid,))
                survey_id = cursor.fetchone()[0]
                for point in series['data']:
                    rows.append((   
                        survey_id,
                        point['year'],
                        point['period'],
                        point['value']
                    ))
                
                # ETL on the one series
                cursor.executescript(read_sql_file('sql/cu/cu_ft_stage.sql')) # Stage Creation
                cursor.executemany(read_sql_file('sql/cu/cu_ft_load.sql'), rows) # Load Into Stage
                cursor.executescript(read_sql_file('sql/cu/cu_ft_merge.sql')) # Merge into main
                cursor.execute(read_sql_file('sql/cu/cu_ft_updated.sql'), (survey_id,)) # Update the series id
                cursor.execute(read_sql_file('sql/insert_etl_load.sql'), etl_load) # document we performed a batch load (not too useful in future but need trail)
                conn.commit()   # Commit
            print(f'Batch {i} of {len(series_ids)} started')

        ####################################################################################################
        # Reattempt ETL and pulls for Initial Fails
        ####################################################################################################
        final_fails = []
        for i in range(0, len(failed_series), 50):
            # Batches of 50
            batch = failed_series[i:i+50]

            # Check how many pulls to the API we've done today
            if check_limits(cursor):
                raise Exception('API Limit Reached - Halting ETL')
        
            # Pull & GET Request
            url = 'https://api.bls.gov/publicAPI/v2/timeseries/data/'
            headers = {
                'Content-type': 'application/json'
            }
            data = {
                'seriesid': batch,
                'startyear': date.today().year - 15,
                'endyear': date.today().year,
                'registrationkey': read_txt('secret/keys.txt')
            }
            response = requests.post(url, data=json.dumps(data), headers=headers)
            result = response.json()

            # Record the API pull
            cursor.execute(read_sql_file('sql/insert_api_pull.sql'), api_pull)
            conn.commit()   # Commiting after we update the api pull request to ensure we count it

            # Check the statuc of the pull
            if not response.ok:
                final_fails.extend(batch)
                continue # continue to the next iteration if we fail

            # Filter the resulting JSON and begin loading
            result = result['Results']['series']
            for series in result:
                rows = []   # List that will be iterated over for the insert statement
                sid = series['seriesID']
                # Grab the primary key for the series ID lookup here
                cursor.execute('select series_id from cu_dim_series where full_series_id=?;', (sid,))
                survey_id = cursor.fetchone()[0]
                for point in series['data']:
                    rows.append((   
                        survey_id,
                        point['year'],
                        point['period'],
                        point['value']
                    ))
                    
                
                # ETL on the one series
                cursor.executescript(read_sql_file('sql/cu/cu_ft_stage.sql')) # Stage Creation
                cursor.executemany(read_sql_file('sql/cu/cu_ft_load.sql'), rows) # Load Into Stage
                cursor.executescript(read_sql_file('sql/cu/cu_ft_merge.sql')) # Merge into main
                cursor.execute(read_sql_file('sql/cu/cu_ft_updated.sql'), (survey_id,)) # Update the series id
                cursor.execute(read_sql_file('sql/insert_etl_load.sql'), etl_load) # document we performed a batch load (not too useful in future but need trail)
                conn.commit()   # Commit
            print(f'Batch {i} of failed {len(failed_series)} started')

    ####################################################################################################
    # Dump any final fails
    ####################################################################################################

    write_txt_list(final_fails, 'bls_data/failed_loads/failed_loads.txt')    
    print('Series Data Loaded')        

#################################################################
# ETL Eligibility Function
#################################################################
def cu_elig_report():
    with open_conn() as conn:
        cursor = conn.cursor()
        start, end = current_window_bounds()
        cursor.execute(read_sql_file('sql/cu/get_series_to_update.sql'), (start,))
        series_ids = [row[0] for row in cursor.fetchall()]

        if len(series_ids) > 0:
            return True
        else:
            return False
