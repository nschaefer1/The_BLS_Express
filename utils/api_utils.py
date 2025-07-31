import requests
from utils.sql_utils import read_sql_file
from utils.date_utils import get_today_as_int


def check_limits(cursor, api_pk, request_date:int = None):
    sql_query = "select count(*) from ft_api where api_pk = ? and request_date = ?;"
    if request_date is None:
        request_date = get_today_as_int()
    cursor.execute_one(sql_query, (api_pk, request_date))
    req = cursor.fetchone()[0]

# Basic JSON pull w/ a GET
def basic_json_get(url):
    data = requests.get(url)
    if data.ok:
        return data.json(), data.status_code
    else:
        return None, data.status_code

