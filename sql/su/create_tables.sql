
create table if not exists su_dim_area (
    area_code text not null unique primary key,
    area_desc text not null,
    
    survey_pk integer,
    etl_transaction_pk integer,
    
    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists su_dim_item (
    item_code text not null unique primary key,
    item_name text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists su_dim_series (
    series_pk integer not null unique primary key,
    series_id text not null unique,
    series_title text,

    area_code text,
    item_code text,

    base_period text,
    last_successful_update integer,
    active_ind boolean not null default 1,
    inactive_reason text,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (area_code) references su_dim_area(area_code),
    foreign key (item_code) references su_dim_item(item_code),
    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists su_ft_series (
    ft_transaction_pk integer not null unique primary key,
    yr integer not null,
    mth text not null,
    val decimal not null,
    series_pk integer not null,
    api_transaction_pk integer,
    etl_transaction_pk integer,

    foreign key (series_pk) references su_dim_series(series_pk) on delete cascade,
    foreign key (api_transaction_pk) references ft_api(api_transaction_pk) on delete cascade,
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk) on delete cascade,
    unique(series_pk, yr, mth)
);