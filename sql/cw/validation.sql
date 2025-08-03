select 
    ds.*
from cw_dim_series as ds
left join cw_dim_area as da
    on ds.area_code = da.area_code
left join cw_dim_item as di
    on ds.item_code = di.item_code
where 1=1
    and ((da.area_code is null) or (di.item_code is null));