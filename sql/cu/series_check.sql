select 
    a.*,
    se.seasonal_id,
    pe.periodicity_id,
    ar.area_id,
    it.item_id,
    ba.base_id
from cu_dim_series as a
left join cu_dim_seasonal as se
    on a.seasonal = se.seasonal_code
left join cu_dim_periodicity as pe
	on a.periodicity = pe.periodicity_code
left join cu_dim_area as ar
	on a.area_code = ar.area_code
left join cu_dim_item as it
	on a.item_code = it.item_code
left join cu_dim_base as ba
	on a.base_code = ba.base_code
where se.seasonal_id is null
	or pe.periodicity_id is null
	or ar.area_id is null
	or it.item_id is null
	or ba.base_id is null;
