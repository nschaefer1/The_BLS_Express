insert into cu_ft_series (yr, mth, val, series_pk, api_transaction_pk, etl_transaction_pk)
values (?,?,?,?,?,?)
on conflict (series_pk, yr, mth) do update set
    val = excluded.val,
    api_transaction_pk = excluded.api_transaction_pk,
    etl_transaction_pk = excluded.etl_transaction_pk;