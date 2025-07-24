update dim_survey
set potential_err_ind = 1,
err_reason = 'Not in Previous Stage',
active_ind = 0,
inactive_reason = 'Last Run Error'
where survey_abb not in (select survey_abb from stage_dim_survey)
    and potential_err_ind = 0
returning *;