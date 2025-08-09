select 
    ee_dim_series.*
from ee_dim_series
left join ee_dim_datatype
    on ee_dim_series.data_type_code = ee_dim_datatype.data_type_code
left join ee_dim_industry
    on ee_dim_series.industry_code = ee_dim_industry.industry_code
where 1=1
    and (
        ee_dim_datatype.data_type_code is null or 
        ee_dim_industry.industry_code is null
    )