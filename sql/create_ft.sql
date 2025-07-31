create table if not exists ft_etl (
    etl_transaction_pk integer not null unique primary key,
    etl_pk integer not null,
    load_date integer not null,
    start_time timestamp,
    end_time timestamp,
    success_ind boolean default 0,
    foreign key (etl_pk) references dim_etl(etl_pk) on delete cascade
);

create table if not exists ft_api (
    api_transaction_pk integer not null unique primary key,
    api_pk integer not null,
    etl_transaction_pk integer not null,
    request_date integer not null,
    response_code integer not null,
    foreign key (api_pk) references dim_api(api_pk) on delete cascade,
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk) on delete cascade
);

