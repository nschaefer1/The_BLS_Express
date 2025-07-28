select
    full_series_id
from cu_dim_series
where 1=1
	and ((last_updated >= ? and last_updated < ?) or last_updated is null)
	and active_ind;