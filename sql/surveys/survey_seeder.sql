insert into dim_survey (
    survey_abb,
    survey_desc
) values (
    ?,?
) ON CONFLICT(survey_abb) DO NOTHING;