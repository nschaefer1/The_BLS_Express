
create table if not exists ce_dim_datatype (
    data_type_code text not null unique primary key,
    data_type_text text not null,
    
    survey_pk integer,
    etl_transaction_pk integer,
    
    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ce_dim_industry (
    industry_code text not null unique primary key,
    industry_name text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ce_dim_supersector (
    supersector_code text not null unique primary key,
    supersector_name text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ce_dim_series (
    series_pk integer not null unique primary key,
    series_id text not null unique,
    series_title text,

    data_type_code text,
    industry_code text,
    supersector_code text,

    last_successful_update integer,
    active_ind boolean not null default 1,
    inactive_reason text,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (data_type_code) references ce_dim_datatype(data_type_code),
    foreign key (industry_code) references ce_dim_industry(industry_code),
    foreign key (supersector_code) references ce_dim_supersector(supersector_code),
    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ce_ft_series (
    ft_transaction_pk integer not null unique primary key,
    yr integer not null,
    mth text not null,
    val decimal not null,
    series_pk integer not null,
    api_transaction_pk integer,
    etl_transaction_pk integer,

    foreign key (series_pk) references ce_dim_series(series_pk) on delete cascade,
    foreign key (api_transaction_pk) references ft_api(api_transaction_pk) on delete cascade,
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk) on delete cascade,
    unique(series_pk, yr, mth)
);