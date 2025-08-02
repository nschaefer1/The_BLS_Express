insert into ap_dim_area
(
    area_code,
    area_desc,
    survey_pk,
    etl_transaction_pk
)

values (?,?,?,?)
on conflict (area_code) do nothing;