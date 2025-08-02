update cu_dim_series
set active_ind = 0,
inactive_reason = ?
where series_pk = ?;