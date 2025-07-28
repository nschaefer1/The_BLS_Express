-- Survey

create table if not exists dim_survey (
    survey_id integer primary key,
    survey_abb text not null unique,
    survey_desc text not null,
    active_ind boolean default 0,
    inactive_reason text default 'Not Setup',
    last_load integer,
    potential_err_ind boolean default 0,
    err_reason text
);   

/**************************************************************************************/
-- CU Variable Tables
/**************************************************************************************/
create table if not exists cu_dim_area (
    area_id integer primary key,
    area_code text not null unique,
    area_name not null,

    survey_id integer,
    foreign key (survey_id) references dim_survey(survey_id)
);

create table if not exists cu_dim_base (
    base_id integer primary key,
    base_code text not null unique,
    base_name not null,

    survey_id integer,
    foreign key (survey_id) references dim_survey(survey_id)
);

create table if not exists cu_dim_item (
    item_id integer primary key,
    item_code text not null unique,
    item_name not null,

    survey_id integer,
    foreign key (survey_id) references dim_survey(survey_id)
);

create table if not exists cu_dim_periodicity (
    periodicity_id integer primary key,
    periodicity_code text not null unique,
    periodicity_name not null,

    survey_id integer,
    foreign key (survey_id) references dim_survey(survey_id)
);

create table if not exists cu_dim_seasonal (
    seasonal_id integer primary key,
    seasonal_code text not null unique,
    seasonal_name not null,

    survey_id integer,
    foreign key (survey_id) references dim_survey(survey_id)
);

/**************************************************************************************/
-- CU Series Tables
/**************************************************************************************/

create table if not exists cu_dim_series (
    series_id integer primary key,

    full_series_id text not null unique,
    seasonal text,
    periodicity text,
    area_code text,
    item_code text,
    base_code text,
    series_title text not null,
    end_year text,
    end_period text,

    survey_id integer,

    active_ind boolean default 1,
    inactive_reason text,
    last_updated timestamp,

    foreign key (survey_id) references dim_survey(survey_id)
);