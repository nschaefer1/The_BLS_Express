import requests
from utils.sql_utils import read_sql_file
from utils.date_utils import get_today_as_int




# Basic JSON pull w/ a GET
def basic_json_get(url):
    data = requests.get(url)
    if data.ok:
        return data.json(), data.status_code
    else:
        return None, data.status_code

