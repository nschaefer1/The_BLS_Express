insert into cw_dim_series 
(
    series_id,
    series_title,
    data_type_code, 
    industry_code,
    survey_pk,
    etl_transaction_pk
)
values (?,?,?,?,?,?)
on conflict (series_id) do nothing;