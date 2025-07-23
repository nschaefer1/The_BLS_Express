
import requests
import pandas as pd
from utils.json_control import write_json, read_json
from utils.log_control import etl_log
from utils.sql_control import read_sql_file
from utils.db_helper import open_conn

class SurveyGETFailed(Exception):
    pass

'''Function that's imported in other modules'''
def full_survey_etl_call():
    survey_dump()
    load_data(transform_json())

'''JSON Dump'''
def survey_dump():
    url = 'https://api.bls.gov/publicAPI/v2/surveys'
    response = requests.get(url)
    data = response.json()
    if data['status'] != 'REQUEST_SUCCEEDED':
        print('Survey GET request failed - raising exception')
        raise SurveyGETFailed('BLS API Survey GET failed')
    else:
        write_json(data, 'bls_data/surveys/dumps/surveys.json')

def transform_json():
    data = read_json('bls_data/surveys/dumps/surveys.json')
    data = pd.DataFrame(data['Results']['survey'])
    data = data.itertuples(index = False, name = None)
    return data

def load_data(data):
    sql_query = read_sql_file('sql/seed_survey.sql')
    with open_conn() as conn:
        conn.executemany(sql_query, data)
        conn.commit()

