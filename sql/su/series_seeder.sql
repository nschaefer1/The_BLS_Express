insert into su_dim_series 
(
    series_id,
    series_title,
    area_code, 
    item_code,
    base_period,
    survey_pk,
    etl_transaction_pk
)
values (?,?,?,?,?,?,?)
on conflict (series_id) do nothing;