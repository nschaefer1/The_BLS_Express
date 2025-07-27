insert into cu_dim_periodicity
(
    periodicity_code,
    periodicity_name,
    survey_id
)

values (?,?,?) 
on conflict (periodicity_code) do nothing
returning *;