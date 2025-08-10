insert into sm_dim_data_type
(
    data_type_code,
    data_type_text,
    survey_pk,
    etl_transaction_pk
)

values (?,?,?,?)
on conflict (data_type_code) do nothing;