select 
    ln_dim_series.*
from ln_dim_series
left join ln_dim_absn
    on ln_dim_series.absn_code = ln_dim_absn.absn_code
left join ln_dim_activity
    on ln_dim_series.activity_code = ln_dim_activity.activity_code
left join ln_dim_ages
    on ln_dim_series.ages_code = ln_dim_ages.ages_code
left join ln_dim_born
    on ln_dim_series.born_code = ln_dim_born.born_code
left join ln_dim_cert
    on ln_dim_series.cert_code = ln_dim_cert.cert_code
left join ln_dim_chld
    on ln_dim_series.chld_code = ln_dim_chld.chld_code
left join ln_dim_class
    on ln_dim_series.class_code = ln_dim_class.class_code
left join ln_dim_disa
    on ln_dim_series.disa_code = ln_dim_disa.disa_code
left join ln_dim_duration
    on ln_dim_series.duration_code = ln_dim_duration.duration_code
left join ln_dim_education
    on ln_dim_series.education_code = ln_dim_education.education_code
left join ln_dim_entr
    on ln_dim_series.entr_code = ln_dim_entr.entr_code
left join ln_dim_expr
    on ln_dim_series.expr_code = ln_dim_expr.expr_code
left join ln_dim_footnote
    on ln_dim_series.footnote_code = ln_dim_footnote.footnote_code
left join ln_dim_hheader
    on ln_dim_series.hheader_code = ln_dim_hheader.hheader_code
left join ln_dim_hour
    on ln_dim_series.hour_code = ln_dim_hour.hour_code
left join ln_dim_indy
    on ln_dim_series.indy_code = ln_dim_indy.indy_code
left join ln_dim_jdes
    on ln_dim_series.jdes_code = ln_dim_jdes.jdes_code
left join ln_dim_lfst
    on ln_dim_series.lfst_code = ln_dim_lfst.lfst_code
left join ln_dim_look
    on ln_dim_series.look_code = ln_dim_look.look_code
left join ln_dim_mari
    on ln_dim_series.mari_code = ln_dim_mari.mari_code
left join ln_dim_mjhs
    on ln_dim_series.mjhs_code = ln_dim_mjhs.mjhs_code
left join ln_dim_occupation
    on ln_dim_series.occupation_code = ln_dim_occupation.occupation_code
left join ln_dim_orig
    on ln_dim_series.orig_code = ln_dim_orig.orig_code
left join ln_dim_pcts
    on ln_dim_series.pcts_code = ln_dim_pcts.pcts_code
left join ln_dim_race
    on ln_dim_series.race_code = ln_dim_race.race_code
left join ln_dim_rjnw
    on ln_dim_series.rjnw_code = ln_dim_rjnw.rjnw_code
left join ln_dim_rnlf
    on ln_dim_series.rnlf_code = ln_dim_rnlf.rnlf_code
left join ln_dim_rwns
    on ln_dim_series.rwns_code = ln_dim_rwns.rwns_code
left join ln_dim_seek
    on ln_dim_series.seek_code = ln_dim_seek.seek_code
left join ln_dim_sexs
    on ln_dim_series.sexs_code = ln_dim_sexs.sexs_code
left join ln_dim_tdat
    on ln_dim_series.tdat_code = ln_dim_tdat.tdat_code
left join ln_dim_tlwk
    on ln_dim_series.tlwk_code = ln_dim_tlwk.tlwk_code
left join ln_dim_vets
    on ln_dim_series.vets_code = ln_dim_vets.vets_code
left join ln_dim_wkst
    on ln_dim_series.wkst_code = ln_dim_wkst.wkst_code
where 1=1
    and (
        ln_dim_absn.absn_code is null or
        ln_dim_activity.activity_code is null or
        ln_dim_ages.ages_code is null or
        ln_dim_born.born_code is null or
        ln_dim_cert.cert_code is null or
        ln_dim_chld.chld_code is null or
        ln_dim_class.class_code is null or
        ln_dim_disa.disa_code is null or
        ln_dim_duration.duration_code is null or
        ln_dim_education.education_code is null or
        ln_dim_entr.entr_code is null or
        ln_dim_expr.expr_code is null or
        ln_dim_footnote.footnote_code is null or
        ln_dim_hheader.hheader_code is null or
        ln_dim_hour.hour_code is null or
        ln_dim_indy.indy_code is null or
        ln_dim_jdes.jdes_code is null or
        ln_dim_lfst.lfst_code is null or
        ln_dim_look.look_code is null or
        ln_dim_mari.mari_code is null or
        ln_dim_mjhs.mjhs_code is null or
        ln_dim_occupation.occupation_code is null or
        ln_dim_orig.orig_code is null or
        ln_dim_pcts.pcts_code is null or
        ln_dim_race.race_code is null or
        ln_dim_rjnw.rjnw_code is null or
        ln_dim_rnlf.rnlf_code is null or
        ln_dim_rwns.rwns_code is null or
        ln_dim_seek.seek_code is null or
        ln_dim_sexs.sexs_code is null or
        ln_dim_tdat.tdat_code is null or
        ln_dim_tlwk.tlwk_code is null or
        ln_dim_vets.vets_code is null or
        ln_dim_wkst.wkst_code is null
    );