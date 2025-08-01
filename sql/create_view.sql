CREATE VIEW v_active_series as
select series_id, last_successful_update from cu_dim_series where active_ind
;