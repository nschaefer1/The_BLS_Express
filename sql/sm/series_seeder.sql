insert into sm_dim_series 
(
    series_id,
    area_code,
    data_type_code, 
    industry_code,
    state_code,
    supersector_code,
    survey_pk,
    etl_transaction_pk
)
values (?,?,?,?,?,?,?,?)
on conflict (series_id) do nothing;