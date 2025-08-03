insert into su_dim_item
(
    item_code,
    item_name,
    survey_pk,
    etl_transaction_pk
)

values (?,?,?,?)
on conflict (item_code) do nothing;