
create table if not exists dim_etl (
    etl_pk integer not null unique primary key,
    etl_desc text not null unique,
    active_ind boolean not null default 1,
    inactive_reason text
);

create table if not exists dim_api (
    api_pk integer not null unique primary key,
    api_desc text not null unique,
    reg_required boolean not null default 1,
    limit_type text,
    limit_amount integer,
    doc_url text,
    key_fp text
);

create table if not exists dim_survey (
    survey_pk integer not null unique primary key,
    survey_abb varchar(2) not null unique,
    survey_desc text not null,

    api_transaction_pk integer,
    etl_transaction_pk integer,
    foreign key (api_transaction_pk) references ft_api(api_transaction_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

