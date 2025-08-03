select 
    ads.*
from ap_dim_series as ads
left join ap_dim_area as ada
    on ads.area_code = ada.area_code
left join ap_dim_item as adi
    on ads.item_code = adi.item_code
where 1=1
    and ((ada.area_code is null) or (adi.item_code is null));