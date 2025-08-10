insert into sm_dim_area
(
    area_code,
    area_name,
    survey_pk,
    etl_transaction_pk
)

values (?,?,?,?)
on conflict (area_code) do nothing;