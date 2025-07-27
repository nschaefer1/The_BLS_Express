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