insert into dim_survey (survey_abb, survey_desc)
select stage.survey_abb, stage.survey_desc
from stage_dim_survey as stage
left join dim_survey as dim 
    on stage.survey_abb = dim.survey_abb
where dim.survey_abb is null
returning *;