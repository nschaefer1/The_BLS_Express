select 
    ce_dim_series.*
from ce_dim_series
left join ce_dim_datatype
    on ce_dim_series.data_type_code = ce_dim_datatype.data_type_code
left join ce_dim_industry
    on ce_dim_series.industry_code = ce_dim_industry.industry_code
left join ce_dim_supersector
    on ce_dim_series.supersector_code = ce_dim_supersector.supersector_code
where 1=1
    and (
        ce_dim_datatype.data_type_code is null or 
        ce_dim_industry.industry_code is null or
        ce_dim_supersector.supersector_code is null
    )