CREATE VIEW IF NOT EXISTS v_active_series as
select series_id, survey_pk, last_successful_update from cu_dim_series where active_ind
UNION
select series_id, survey_pk, last_successful_update from ap_dim_series where active_ind
UNION
select series_id, survey_pk, last_successful_update from su_dim_series where active_ind
UNION
select series_id, survey_pk, last_successful_update from cw_dim_series where active_ind
UNION
select series_id, survey_pk, last_successful_update from ln_dim_series where active_ind
UNION
select series_id, survey_pk, last_successful_update from ce_dim_series where active_ind
UNION
select series_id, survey_pk, last_successful_update from sm_dim_series where active_ind
;