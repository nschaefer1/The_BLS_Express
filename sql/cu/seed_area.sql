insert into cu_dim_area 
(
    area_code,
    area_name,
    survey_id
)

values (?,?,?) 
on conflict (area_code) do nothing
returning *;