select max(pull_date)
from ft_api_pulls
where pull_desc = ?;
