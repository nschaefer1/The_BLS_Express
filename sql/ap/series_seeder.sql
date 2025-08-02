insert into ap_dim_series 
(
    series_id,
    series_title,
    area_code, 
    item_code,
    survey_pk,
    etl_transaction_pk
)
values (?,?,?,?,?,?)
on conflict (series_id) do nothing;