import pandas as pd


# Helper Modules
from utils.db_helper import open_conn, timestamp_outside_window
from utils.dump_control import read_json, write_json
from utils.web_scraper import basic_json_get
from utils.sql_control import read_sql_file


#################################################################
# ETL
#################################################################

def etl_call_surveys():
    desc = 'survey_list'
    with open_conn() as conn:
        cursor = conn.cursor()
        cursor.execute(read_sql_file('sql/check_api_pull.sql'), (desc,))
        ts = cursor.fetchone()[0]
        
        if (ts is None) or (ts and timestamp_outside_window(ts)):
            data = basic_json_get('https://api.bls.gov/publicAPI/v2/surveys')
            write_json(data, 'bls_data/surveys/dumps/surveys.json')
            cursor.execute(read_sql_file('sql/insert_api_pull.sql'), (desc, 1))
        else:
            data = None

    if data is None: # Check to see if the data is none, if so, just read the previous JSON file dump
        data = read_json('bls_data/surveys/dumps/surveys.json')
        data = data['Results']['survey']
    
    data = pd.DataFrame(data)[['survey_abbreviation', 'survey_name']]
    data.columns = ['abb', 'survey']
    data = [tuple(tup) for tup in data.itertuples(index=False, name=None)]

    with open_conn() as conn:
        cursor = conn.cursor()
        cursor.execute(read_sql_file('sql/check_etl_load.sql'), (desc,))
        ts = cursor.fetchone()[0]
        if (ts is None) or (ts and timestamp_outside_window(ts)):
            cursor.executemany(read_sql_file('sql/surveys/survey_seeder.sql'), data)
            cursor.execute(read_sql_file('sql/insert_etl_load.sql'), (desc,))
    
    print('Surveys Data Loaded')
    

#################################################################
# ETL Eligibility Function
#################################################################

def survey_elig_report():
    desc = 'survey_list'
    with open_conn() as conn:
        cursor = conn.cursor()
        cursor.execute(read_sql_file('sql/check_api_pull.sql'), (desc,))
        ts = cursor.fetchone()[0]
        return (ts is None) or (ts and timestamp_outside_window(ts))