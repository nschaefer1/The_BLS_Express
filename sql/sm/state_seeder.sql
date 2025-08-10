insert into sm_dim_state
(
    state_code,
    state_name,
    survey_pk,
    etl_transaction_pk
)

values (?,?,?,?)
on conflict (state_code) do nothing;