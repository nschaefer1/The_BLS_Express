insert into cu_dim_base 
(
    base_code,
    base_name,
    survey_id
)

values (?,?,?) 
on conflict (base_code) do nothing
returning *;