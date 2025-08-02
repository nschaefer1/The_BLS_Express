CREATE VIEW IF NOT EXISTS v_active_series as
select series_id, survey_pk, last_successful_update from cu_dim_series where active_ind
;