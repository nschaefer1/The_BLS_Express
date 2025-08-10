-- API STEPS

insert into dim_api
(api_desc, reg_required, limit_type, limit_amount, doc_url)
values ('bls_public', 0, 'day', 25, 'https://api.bls.gov/publicAPI/v2/')
on conflict (api_desc) do nothing;

insert into dim_api
(api_desc, reg_required, limit_type, limit_amount, doc_url)
values ('bls_private', 1, 'day', 500, 'https://www.bls.gov/developers/api_signature_v2.htm')
on conflict (api_desc) do nothing;

-- SURVEYS

insert into dim_etl
(etl_desc, active_ind, inactive_reason)
values ('survey_list_ingestion', 1, NULL)
on conflict (etl_desc) do nothing;

-- CU STEPS
insert into dim_etl
(etl_desc, active_ind, inactive_reason)
values ('cu_variable_ingestion', 1, NULL)
on conflict (etl_desc) do nothing;

insert into dim_etl
(etl_desc, active_ind, inactive_reason)
values ('cu_series_etl', 1, NULL)
on conflict (etl_desc) do nothing;

-- AP STEPS

insert into dim_etl
(etl_desc, active_ind, inactive_reason)
values ('ap_variable_ingestion', 1, NULL)
on conflict (etl_desc) do nothing;

insert into dim_etl
(etl_desc, active_ind, inactive_reason)
values ('ap_series_etl', 1, NULL)
on conflict (etl_desc) do nothing;

-- SU STEPS

insert into dim_etl
(etl_desc, active_ind, inactive_reason)
values ('su_variable_ingestion', 1, NULL)
on conflict (etl_desc) do nothing;

insert into dim_etl
(etl_desc, active_ind, inactive_reason)
values ('su_series_etl', 1, NULL)
on conflict (etl_desc) do nothing;

-- CW STEPS

insert into dim_etl
(etl_desc, active_ind, inactive_reason)
values ('cw_variable_ingestion', 1, NULL)
on conflict (etl_desc) do nothing;

insert into dim_etl
(etl_desc, active_ind, inactive_reason)
values ('cw_series_etl', 1, NULL)
on conflict (etl_desc) do nothing;

-- LN STEPS

insert into dim_etl
(etl_desc, active_ind, inactive_reason)
values ('ln_variable_ingestion', 1, NULL)
on conflict (etl_desc) do nothing;

insert into dim_etl
(etl_desc, active_ind, inactive_reason)
values ('ln_series_etl', 1, NULL)
on conflict (etl_desc) do nothing;

-- CE STEPS

insert into dim_etl
(etl_desc, active_ind, inactive_reason)
values ('ce_variable_ingestion', 1, NULL)
on conflict (etl_desc) do nothing;

insert into dim_etl
(etl_desc, active_ind, inactive_reason)
values ('ce_series_etl', 1, NULL)
on conflict (etl_desc) do nothing;

-- SM STEPS

insert into dim_etl
(etl_desc, active_ind, inactive_reason)
values ('sm_variable_ingestion', 1, NULL)
on conflict (etl_desc) do nothing;

insert into dim_etl
(etl_desc, active_ind, inactive_reason)
values ('sm_series_etl', 1, NULL)
on conflict (etl_desc) do nothing;