insert into dim_survey (
    survey_abb,
    survey_desc,
    api_transaction_pk,
    etl_transaction_pk
) values (
    ?,?,?,?
) ON CONFLICT(survey_abb) DO NOTHING;