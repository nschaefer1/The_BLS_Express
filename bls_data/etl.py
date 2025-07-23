
# Prebuilt Libraries
import pandas as pd
import sys
import os

# Util Modules
from utils.log_control import etl_log
from utils.db_helper import open_conn
from utils.sql_control import read_sql_file

# ETL Process Modules
from bls_data.surveys.surveys import full_survey_etl_call, SurveyGETFailed



#############################################
# ETL PROCESS STARTS HERE
etl_log('ETL Process Starting')
#############################################

# Ensure dimension tables exist
with open_conn() as conn:
    sql_query = read_sql_file('sql/create_dim.sql')
    conn.executescript(sql_query)
    conn.commit()
    etl_log('Dimension (DIM) script ran')

'''
# Ensure fact tables exist
with open_conn() as conn:
    sql_query = read_sql_file('sql/create_ft.sql')
    conn.executescript(sql_query)
    conn.commit()
    etl_log('Dimension (DIM) script ran')
'''
etl_log('Setup Complete')

#############################################
# ETL Surveys
etl_log('Starting on Surveys...')
#############################################

try:
    full_survey_etl_call()
except SurveyGETFailed as e:
    etl_log(f'ETL halted: {e}')
    raise
except Exception as e:
    etl_log(f'ETL halted: {e}')
    raise

etl_log('Surveys Loaded')

#############################################
# 
#############################################