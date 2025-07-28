create table if not exists ft_api_pulls (
    pull_id integer primary key,
    pull_desc text not null,
    public_api_ind boolean default 0,
    pull_date timestamp default (datetime('now', 'localtime'))
);

create table if not exists ft_etl_load (
    load_id integer primary key,
    load_desc text not null,
    load_date timestamp default (datetime('now', 'localtime'))
);

create table if not exists cu_ft_transaction (
    trans_id integer primary key,
    series_id integer not null,
    yr integer not null,
    mnth text not null,
    val decimal not null,
    foreign key (series_id) references cu_dim_series(series_id) on delete cascade,
    unique (series_id, yr, mnth)
);