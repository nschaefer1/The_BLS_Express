
# Prebuilt Libraries
import pandas as pd
import sys
import os

# Custom Modules
from utils.log_control import etl_log
from utils.db_helper import open_conn
from utils.sql_control import read_sql_file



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

# Survey ETL Control
