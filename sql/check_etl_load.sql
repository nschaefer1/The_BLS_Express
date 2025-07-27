select max(load_date) 
from ft_etl_load
where load_desc = ?;