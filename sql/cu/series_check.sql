select 
    a.*,
    se.seasonal_id,
    pe.periodicity_id,
    ar.area_id,
    it.item_id,
    ba.base_id
from cu_dim_series as a
left join cu_dim_seasonal as se
    on trim(a.seasonal) = trim(se.seasonal_code)
left join cu_dim_periodicity as pe
	on trim(a.periodicity) = trim(pe.periodicity_code)
left join cu_dim_area as ar
	on trim(a.area_code) = trim(ar.area_code)
left join cu_dim_item as it
	on trim(a.item_code) = trim(it.item_code)
left join cu_dim_base as ba
	on trim(a.base_code) = trim(ba.base_code)
where se.seasonal_id is null
	or pe.periodicity_id is null
	or ar.area_id is null
	or it.item_id is null
	or ba.base_id is null;
