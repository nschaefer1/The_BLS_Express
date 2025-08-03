select 
    cds.*
from cu_dim_series as cds
left join cu_dim_area as cda
    on cds.area_code = cda.area_code
left join cu_dim_item as cdi
    on cds.item_code = cdi.item_code
where 1=1
    and ((cda.area_code is null) or (cdi.item_code is null));