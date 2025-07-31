
create table if not exists dim_etl (
    etl_pk integer not null unique primary key,
    etl_desc text not null unique,
    active_ind boolean not null default 1,
    inactive_reason text,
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