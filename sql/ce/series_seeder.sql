insert into ce_dim_series 
(
    series_id,
    data_type_code, 
    industry_code,
    supersector_code,
    survey_pk,
    etl_transaction_pk
)
values (?,?,?,?,?,?)
on conflict (series_id) do nothing;