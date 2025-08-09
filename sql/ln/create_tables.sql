
create table if not exists ln_dim_absn (
    absn_code text not null unique primary key,
    absn_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_activity (
    activity_code text not null unique primary key,
    activity_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_ages (
    ages_code text not null unique primary key,
    ages_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_born (
    born_code text not null unique primary key,
    born_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_cert (
    cert_code text not null unique primary key,
    cert_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_chld (
    chld_code text not null unique primary key,
    chld_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_class (
    class_code text not null unique primary key,
    class_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_disa (
    disa_code text not null unique primary key,
    disa_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_duration (
    duration_code text not null unique primary key,
    duration_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_education (
    education_code text not null unique primary key,
    education_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_entr (
    entr_code text not null unique primary key,
    entr_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_expr (
    expr_code text not null unique primary key,
    expr_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_footnote (
    footnote_code text not null unique primary key,
    footnote_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_hheader (
    hheader_code text not null unique primary key,
    hheader_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_hour (
    hour_code text not null unique primary key,
    hour_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_indy (
    indy_code text not null unique primary key,
    indy_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_jdes (
    jdes_code text not null unique primary key,
    jdes_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_lfst (
    lfst_code text not null unique primary key,
    lfst_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_look (
    look_code text not null unique primary key,
    look_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_mari (
    mari_code text not null unique primary key,
    mari_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_mjhs (
    mjhs_code text not null unique primary key,
    mjhs_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_occupation (
    occupation_code text not null unique primary key,
    occupation_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_orig (
    orig_code text not null unique primary key,
    orig_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_pcts (
    pcts_code text not null unique primary key,
    pcts_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_race (
    race_code text not null unique primary key,
    race_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_rjnw (
    rjnw_code text not null unique primary key,
    rjnw_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_rnlf (
    rnlf_code text not null unique primary key,
    rnlf_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_rwns (
    rwns_code text not null unique primary key,
    rwns_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_seek (
    seek_code text not null unique primary key,
    seek_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_sexs (
    sexs_code text not null unique primary key,
    sexs_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_tdat (
    tdat_code text not null unique primary key,
    tdat_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_tlwk (
    tlwk_code text not null unique primary key,
    tlwk_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_vets (
    vets_code text not null unique primary key,
    vets_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_dim_wkst (
    wkst_code text not null unique primary key,
    wkst_text text not null,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);



create table if not exists ln_dim_series (
    series_pk integer not null unique primary key,
    series_id text not null unique,
    series_title text,

    absn_code text, 
    activity_code text, 
    ages_code text, 
    born_code text, 
    cert_code text, 
    chld_code text, 
    class_code text, 
    disa_code text, 
    duration_code text, 
    education_code text, 
    entr_code text, 
    expr_code text, 
    footnote_code text, 
    hheader_code text, 
    hour_code text, 
    indy_code text, 
    jdes_code text, 
    lfst_code text, 
    look_code text, 
    mari_code text, 
    mjhs_code text, 
    occupation_code text, 
    orig_code text, 
    pcts_code text, 
    race_code text, 
    rjnw_code text, 
    rnlf_code text, 
    rwns_code text, 
    seek_code text, 
    sexs_code text, 
    tdat_code text, 
    tlwk_code text, 
    vets_code text, 
    wkst_code text, 

    last_successful_update integer,
    active_ind boolean not null default 1,
    inactive_reason text,

    survey_pk integer,
    etl_transaction_pk integer,

    foreign key (absn_code) references ln_dim_absn(absn_code),
    foreign key (activity_code) references ln_dim_activity(activity_code),
    foreign key (ages_code) references ln_dim_ages(ages_code),
    foreign key (born_code) references ln_dim_born(born_code),
    foreign key (cert_code) references ln_dim_cert(cert_code),
    foreign key (chld_code) references ln_dim_chld(chld_code),
    foreign key (class_code) references ln_dim_class(class_code),
    foreign key (disa_code) references ln_dim_disa(disa_code),
    foreign key (duration_code) references ln_dim_duration(duration_code),
    foreign key (education_code) references ln_dim_education(education_code),
    foreign key (entr_code) references ln_dim_entr(entr_code),
    foreign key (expr_code) references ln_dim_expr(expr_code),
    foreign key (footnote_code) references ln_dim_footnote(footnote_code),
    foreign key (hheader_code) references ln_dim_hheader(hheader_code),
    foreign key (hour_code) references ln_dim_hour(hour_code),
    foreign key (indy_code) references ln_dim_indy(indy_code),
    foreign key (jdes_code) references ln_dim_jdes(jdes_code),
    foreign key (lfst_code) references ln_dim_lfst(lfst_code),
    foreign key (look_code) references ln_dim_look(look_code),
    foreign key (mari_code) references ln_dim_mari(mari_code),
    foreign key (mjhs_code) references ln_dim_mjhs(mjhs_code),
    foreign key (occupation_code) references ln_dim_occupation(occupation_code),
    foreign key (orig_code) references ln_dim_orig(orig_code),
    foreign key (pcts_code) references ln_dim_pcts(pcts_code),
    foreign key (race_code) references ln_dim_race(race_code),
    foreign key (rjnw_code) references ln_dim_rjnw(rjnw_code),
    foreign key (rnlf_code) references ln_dim_rnlf(rnlf_code),
    foreign key (rwns_code) references ln_dim_rwns(rwns_code),
    foreign key (seek_code) references ln_dim_seek(seek_code),
    foreign key (sexs_code) references ln_dim_sexs(sexs_code),
    foreign key (tdat_code) references ln_dim_tdat(tdat_code),
    foreign key (tlwk_code) references ln_dim_tlwk(tlwk_code),
    foreign key (vets_code) references ln_dim_vets(vets_code),
    foreign key (wkst_code) references ln_dim_wkst(wkst_code),

    foreign key (survey_pk) references dim_survey(survey_pk),
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk)
);

create table if not exists ln_ft_series (
    ft_transaction_pk integer not null unique primary key,
    yr integer not null,
    mth text not null,
    val decimal not null,
    series_pk integer not null,
    api_transaction_pk integer,
    etl_transaction_pk integer,

    foreign key (series_pk) references ln_dim_series(series_pk) on delete cascade,
    foreign key (api_transaction_pk) references ft_api(api_transaction_pk) on delete cascade,
    foreign key (etl_transaction_pk) references ft_etl(etl_transaction_pk) on delete cascade,
    unique(series_pk, yr, mth)
);