
create table if not exists cu_dim_area (
    area_code text not null unique primary key,
    area_desc text not null,
    
    survey_pk integer,
    etl_transaction_pk integer,
    
    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists cu_dim_item (
    item_code text not null unique primary key,
    item_name text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists cu_dim_series (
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

    foreign key (area_code) references cu_dim_area(area_code),
    foreign key (item_code) references cu_dim_item(item_code),
    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);