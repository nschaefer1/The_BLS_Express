insert into cu_dim_series
(
    full_series_id,
    seasonal,
    periodicity,
    area_code,
    item_code,
    base_code,
    series_title,
    end_year,
    end_period,

    survey_id
)

values 
(
    ?,
    ?,
    ?,
    ?,
    ?,
    ?,
    ?,
    ?,
    ?,

    ?
)

on conflict (full_series_id) do nothing
returning *;