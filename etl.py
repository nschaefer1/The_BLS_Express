
# Prebuilt Libraries
import pandas as pd
import sys
import os

# Util Modules
from utils.db_helper import open_conn
from utils.sql_control import read_sql_file


#################################################################
# 
#################################################################

# Ensure dimension tables exist
with open_conn() as conn:
    sql_query = read_sql_file('sql/create_dim.sql')
    conn.executescript(sql_query)
    conn.commit()

