insert into cu_dim_item
(
    item_code,
    item_name,
    survey_id
)

values (?,?,?) 
on conflict (item_code) do nothing
returning *;