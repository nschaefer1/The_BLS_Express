update cu_dim_series 
set last_updated = date('now', 'localtime')
where series_id = ?;