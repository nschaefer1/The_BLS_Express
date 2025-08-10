insert into ce_dim_supersector
(
    supersector_code,
    supersector_name,
    survey_pk,
    etl_transaction_pk
)

values (?,?,?,?)
on conflict (supersector_code) do nothing;