from datetime import datetime, date
from dateutil.relativedelta import relativedelta

#################################################################
# Get Current Time
#################################################################

def get_current_time():
    return datetime.now().strftime('%Y-%m-%d %H:%M:%S')

#################################################################
# Date Converters and Current Window testing
#################################################################

def get_curr_window_bounds(day_bound=25, as_int=True):

    if day_bound > 28:
        raise Exception('Day bound has to be at or below 28')

    today = date.today()

    starting_date = date(today.year, today.month, day_bound)
    
    if today.day >= day_bound:
        lower_bound = starting_date
        upper_bound = today + relativedelta(months=1) - relativedelta(days=1)
    else:
        lower_bound = starting_date - relativedelta(months=1)
        upper_bound = starting_date - relativedelta(days=1)

    if as_int:
        lower_bound = int(lower_bound.strftime('%Y%m%d'))
        upper_bound = int(upper_bound.strftime('%Y%m%d'))
    
    return lower_bound, upper_bound

def get_today_as_int():
    today = date.today()
    return int(today.strftime('%Y%m%d'))

def convert_date_to_int(d):
    return int(d.strftime('%Y%m%d'))

