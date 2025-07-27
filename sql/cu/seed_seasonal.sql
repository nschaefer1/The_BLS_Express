insert into cu_dim_seasonal
(
    seasonal_code,
    seasonal_name,
    survey_id
)

values (?,?,?) 
on conflict (seasonal_code) do nothing
returning *;