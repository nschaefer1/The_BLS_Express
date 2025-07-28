

from utils.db_helper import today_bounds

def check_limits(cursor):
    sql = 'select count(*) from ft_api_pulls where pull_date >= ? and pull_date < ? and public_api_ind = 0;'
    start, end = today_bounds()
    
    cursor.execute(sql, (start, end))
    cnt = cursor.fetchone()[0]

    if cnt >= 500:
        return True
    else:
        return False



