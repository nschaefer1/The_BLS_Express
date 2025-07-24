
import requests
import pandas as pd

from utils.json_control import write_json, read_json
from utils.log_control import etl_log, csv_log
from utils.sql_control import read_sql_file
from utils.db_helper import open_conn


############################################################
# ETL Caller
############################################################
'''Complete ETL Caller'''
def full_survey_etl_call():
    survey_dump()
    data = transform_json()
    load_data(data)


############################################################
# Extract
############################################################

'''GETs Survey list from BLS API and DUMPs - Error raised if GET fails'''
def survey_dump():
    url = 'https://api.bls.gov/publicAPI/v2/surveys'
    response = requests.get(url)
    data = response.json()
    if data['status'] != 'REQUEST_SUCCEEDED':
        etl_log('Survey GET request failed - raising error')
        raise Exception('BLS API Survey GET failed')
    else:
        write_json(data, 'bls_data/surveys/dumps/surveys.json')


############################################################
# Transform
############################################################

'''Transform the JSON into dataframe and list of tuples for load'''
def transform_json():
    try:
        data = read_json('bls_data/surveys/dumps/surveys.json')
    except (FileExistsError, FileNotFoundError) as e:
        etl_log(f'JSON dump for Surveys not found - raising error: {e}')
        raise Exception('JSON dump not found')
    
    data = pd.DataFrame(data['Results']['survey'])
    data = data.itertuples(index = False, name = None)
    return data


############################################################
# Load
############################################################

'''LOAD data into DB'''
def load_data(data):
    try:
        with open_conn() as conn:
            cursor = conn.cursor()
            cursor.execute(read_sql_file('sql/surveys/1_create_stage.sql'))
            cursor.executemany(read_sql_file('sql/surveys/2_stage_survey.sql'), data)

            cursor.execute(read_sql_file('sql/surveys/3_load_stage.sql'))
            new_rows = cursor.fetchall()
            if new_rows:
                etl_log(f'{len(new_rows)} New SURVEY rows created')
                csv_log(new_rows, 'bls_data/new_records/new_surveys.csv')

            cursor.execute(read_sql_file('sql/surveys/4_error_flag.sql'))
            stale_rows = cursor.fetchall()
            if stale_rows:
                etl_log(f'{len(stale_rows)} Stale SURVEY rows detected')
                csv_log(stale_rows, 'bls_data/stale_records/stale_surveys.csv')

            cursor.execute(read_sql_file('sql/surveys/5_stage_close.sql'))
            conn.commit()
    except Exception as e:
        etl_log(f'Survey SQL step not found: {e}')
        raise

