create table if not exists dim_survey (
    survey_id int primary key,
    survey_abb text not null unique,
    survey_desc text not null unique,
    survey_series_url text,
    active_ind boolean default 0,
    inactive_reason text default 'Not Setup',
    last_load int,
    potential_err_ind boolean default 0,
    err_reason text
);
