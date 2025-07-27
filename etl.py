
# Prebuilt Libraries
import pandas as pd
import sys
import os

# Util Modules
from utils.db_helper import open_conn
from utils.sql_control import read_sql_file

# ETL Modules
from bls_data.surveys.surveys import etl_call_surveys


#################################################################
# Database Setup
#################################################################

# Ensure dimension tables exist
with open_conn() as conn:
    sql_query = read_sql_file('sql/create_dim.sql')
    conn.executescript(sql_query)
    sql_query = read_sql_file('sql/create_ft.sql')
    conn.executescript(sql_query)
    conn.commit()

#################################################################
# Seeding
#################################################################

# Surveys
etl_call_surveys()

# CU Variable & Series ETL
from bls_data.surveys.cu.cu import etl_call_cu
etl_call_cu()