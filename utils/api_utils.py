import requests
import json
import pandas as pd
import logging
from datetime import date
from utils.sql_utils import read_sql_file
from utils.date_utils import get_today_as_int
from utils.txt_utils import read_txt




# Basic JSON pull w/ a GET
def basic_json_get(url):
    data = requests.get(url)
    if data.ok:
        return data.json(), data.status_code
    else:
        return None, data.status_code

# Multiple Series Retrieval
def post_multiple_series(series_id_list, desired_columns=['year', 'period', 'value']):
    if len(series_id_list) > 50:
        raise Exception('Series ID List Too Long')
    series_id_list = [item.strip() for item in series_id_list]
    headers = {'Content-type': 'application/json'}
    data = json.dumps({
        'seriesid': series_id_list,
        'startyear': date.today().year-14,
        'endyear': date.today().year,
        'registrationkey': read_txt('secret/keys.txt')
    })
    response = requests.post('https://api.bls.gov/publicAPI/v2/timeseries/data/',
                            data = data,
                            headers=headers)
    
    invalid_series = []
    series_dataframes = {}

    if response.status_code == 200:
        json_data = response.json()
        for series in json_data['Results']['series']:
            series_id = series['seriesID']
            df = pd.DataFrame(series['data'])

            has_req_cols = all(field in df.columns for field in desired_columns)
            has_data = not df.empty
            valid = has_req_cols and has_data

            if valid:
                df = df[desired_columns]
                df['value'] = pd.to_numeric(df['value'], errors='coerce')
                df = df.dropna(subset=['value'])
            else:
                invalid_series.append(series_id)
            
            series_dataframes[series_id] = df
    
    return series_dataframes, invalid_series, response.status_code
