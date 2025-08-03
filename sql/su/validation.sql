select 
    sda.*
from su_dim_series as sds
left join su_dim_area as sda
    on sds.area_code = sda.area_code
left join su_dim_item as sdi
    on sds.item_code = sdi.item_code
where 1=1
    and ((sda.area_code is null) or (sdi.item_code is null));