insert into ce_dim_industry
(
    industry_code,
    industry_name,
    survey_pk,
    etl_transaction_pk
)

values (?,?,?,?)
on conflict (industry_code) do nothing;