select 
    sm_dim_series.*
from sm_dim_series
left join sm_dim_area
    on sm_dim_series.area_code = sm_dim_area.area_code
left join sm_dim_data_type
    on sm_dim_series.data_type_code = sm_dim_data_type.data_type_code
left join sm_dim_industry
    on sm_dim_series.industry_code = sm_dim_industry.industry_code
left join sm_dim_state
    on sm_dim_series.state_code = sm_dim_state.state_code
left join sm_dim_supersector
    on sm_dim_series.supersector_code = sm_dim_supersector.supersector_code
where 1=1
    and (
        sm_dim_area.area_code is null or
        sm_dim_data_type.data_type_code is null or 
        sm_dim_industry.industry_code is null or
        sm_dim_state.state_code is null or
        sm_dim_supersector.supersector_code is null
    )