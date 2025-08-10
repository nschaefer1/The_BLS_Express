import sqlite3 as sql
import os
import pandas as pd
import logging


#################################################################
# Custom Modules
#################################################################
from utils.sql_utils import read_sql_file
from utils.date_utils import get_today_as_int


#################################################################
# Database Manager Class
#################################################################

class DatabaseManager:

    db_path = 'database.db'

    def __init__(self):
        self.conn = sql.connect(self.db_path)
        self.cursor = self.conn.cursor()

        # Database Structure
        self.executescript(read_sql_file('sql/create_dim.sql'))
        self.executescript(read_sql_file('sql/create_ft.sql'))

        # Survey DB Structure
        paths =[
            'sql/cu/create_tables.sql',
            'sql/ap/create_tables.sql',
            'sql/su/create_tables.sql',
            'sql/cw/create_tables.sql',
            'sql/ln/create_tables.sql',
            'sql/ce/create_tables.sql',
            'sql/sm/create_tables.sql'
        ]
        for path in paths:
            self.executescript(read_sql_file(path))

        # Initialization of the Indexes and dim seeders
        self.initialize_indexes()
        self.executescript(read_sql_file('sql/initial_dim_seeder.sql'))
        self.executescript(read_sql_file('sql/create_view.sql'))



        # Logging
        logging.info('Database class instantiated successfully and database configured')
        self.commit()

    def execute(self, query, params=None):
        try:
            if params:
                return self.cursor.execute(query, params).fetchall()
            return self.cursor.execute(query).fetchall()
        except Exception as e:
            self.conn.rollback()
            logging.exception('Execute failed, transaction rolled back.')
            raise
    
    def execute_one(self, query, params=None):
        try:
            if params:
                return self.cursor.execute(query, params).fetchone()
            return self.cursor.execute(query).fetchone()
        except Exception as e:
            self.conn.rollback()
            logging.exception('Execute failed, transaction rolled back.')
            raise

    def executemany(self, query, params):
        try: 
            val = params
            if isinstance(params, pd.DataFrame):
                val = [tuple(row) for row in val.itertuples(index=False, name=None)]
            self.cursor.executemany(query, val)
        except Exception as e:
            self.conn.rollback()
            logging.exception('Execute failed, transaction rolled back.')
            raise
    
    def executescript(self, query):
        try:
            self.cursor.executescript(query)
        except Exception as e:
            self.conn.rollback()
            logging.exception('Execute failed, transaction rolled back.')
            raise
        
    def close(self):
        logging.info('Database connection closing')
        self.conn.close()

    def commit(self):
        logging.info('Database commit called')
        self.conn.commit()

    def delete_db(self):
        logging.error('Delete database called')
        if os.path.exists(self.db_path):
            os.remove(self.db_path)

    def initialize_indexes(self):
        index_definitions = [
            ("idx_ft_etl_etl_pk", "CREATE INDEX idx_ft_etl_etl_pk ON ft_etl(etl_pk);"),

            ("idx_ft_api_api_pk", "CREATE INDEX idx_ft_api_api_pk ON ft_api(api_pk);"),
            ("idx_ft_api_etl_transaction_pk", "CREATE INDEX idx_ft_api_etl_transaction_pk ON ft_api(etl_transaction_pk);"),

            ("idx_dim_survey_api_transaction_pk", "CREATE INDEX idx_dim_survey_api_transaction_pk ON dim_survey(api_transaction_pk);"),
            ("idx_dim_survey_etl_transaction_pk", "CREATE INDEX idx_dim_survey_etl_transaction_pk ON dim_survey(etl_transaction_pk);"),

            # CU Steps
            # Area 
            ("idx_cu_dim_area_survey_pk", "CREATE INDEX idx_cu_dim_area_survey_pk ON cu_dim_area(survey_pk);"),
            ("idx_cu_dim_area_etl_transaction_pk", "CREATE INDEX idx_cu_dim_area_etl_transaction_pk ON cu_dim_area(etl_transaction_pk);"),
            # Item
            ("idx_cu_dim_item_survey_pk", "CREATE INDEX idx_cu_dim_item_survey_pk ON cu_dim_item(survey_pk);"),
            ("idx_cu_dim_item_etl_transaction_pk", "CREATE INDEX idx_cu_dim_item_etl_transaction_pk ON cu_dim_item(etl_transaction_pk);"),
            # Series
            ("idx_cu_dim_series_area_code", "CREATE INDEX idx_cu_dim_series_area_code ON cu_dim_series(area_code);"),
            ("idx_cu_dim_series_item_code", "CREATE INDEX idx_cu_dim_series_item_code ON cu_dim_series(item_code);"),
            ("idx_cu_dim_series_survey_pk", "CREATE INDEX idx_cu_dim_series_survey_pk ON cu_dim_series(survey_pk);"),
            ("idx_cu_dim_series_etl_transaction_pk", "CREATE INDEX idx_cu_dim_series_etl_transaction_pk ON cu_dim_series(etl_transaction_pk);"),
            # FT
            ("idx_cu_ft_series_series_pk", "CREATE INDEX idx_cu_ft_series_series_pk ON cu_ft_series(series_pk);"),
            ("idx_cu_ft_series_api_transaction_pk", "CREATE INDEX idx_cu_ft_series_api_transaction_pk ON cu_ft_series(api_transaction_pk);"),
            ("idx_cu_ft_series_etl_transaction_pk", "CREATE INDEX idx_cu_ft_series_etl_transaction_pk ON cu_ft_series(etl_transaction_pk);"),
            ("idx_cu_ft_series_series_yr_mth", "CREATE INDEX idx_cu_ft_series_series_yr_mth ON cu_ft_series(series_pk, yr, mth);"),

            # AP Steps
            # Area 
            ("idx_ap_dim_area_survey_pk", "CREATE INDEX idx_ap_dim_area_survey_pk ON ap_dim_area(survey_pk);"),
            ("idx_ap_dim_area_etl_transaction_pk", "CREATE INDEX idx_ap_dim_area_etl_transaction_pk ON ap_dim_area(etl_transaction_pk);"),
            # Item
            ("idx_ap_dim_item_survey_pk", "CREATE INDEX idx_ap_dim_item_survey_pk ON ap_dim_item(survey_pk);"),
            ("idx_ap_dim_item_etl_transaction_pk", "CREATE INDEX idx_ap_dim_item_etl_transaction_pk ON ap_dim_item(etl_transaction_pk);"),
            # Series
            ("idx_ap_dim_series_area_code", "CREATE INDEX idx_ap_dim_series_area_code ON ap_dim_series(area_code);"),
            ("idx_ap_dim_series_item_code", "CREATE INDEX idx_ap_dim_series_item_code ON ap_dim_series(item_code);"),
            ("idx_ap_dim_series_survey_pk", "CREATE INDEX idx_ap_dim_series_survey_pk ON ap_dim_series(survey_pk);"),
            ("idx_ap_dim_series_etl_transaction_pk", "CREATE INDEX idx_ap_dim_series_etl_transaction_pk ON ap_dim_series(etl_transaction_pk);"),
            # FT
            ("idx_ap_ft_series_series_pk", "CREATE INDEX idx_ap_ft_series_series_pk ON ap_ft_series(series_pk);"),
            ("idx_ap_ft_series_api_transaction_pk", "CREATE INDEX idx_ap_ft_series_api_transaction_pk ON ap_ft_series(api_transaction_pk);"),
            ("idx_ap_ft_series_etl_transaction_pk", "CREATE INDEX idx_ap_ft_series_etl_transaction_pk ON ap_ft_series(etl_transaction_pk);"),
            ("idx_ap_ft_series_series_yr_mth", "CREATE INDEX idx_ap_ft_series_series_yr_mth ON ap_ft_series(series_pk, yr, mth);"),

            # CW Steps
            # Area 
            ("idx_su_dim_area_survey_pk", "CREATE INDEX idx_su_dim_area_survey_pk ON su_dim_area(survey_pk);"),
            ("idx_su_dim_area_etl_transaction_pk", "CREATE INDEX idx_su_dim_area_etl_transaction_pk ON su_dim_area(etl_transaction_pk);"),
            # Item
            ("idx_su_dim_item_survey_pk", "CREATE INDEX idx_su_dim_item_survey_pk ON su_dim_item(survey_pk);"),
            ("idx_su_dim_item_etl_transaction_pk", "CREATE INDEX idx_su_dim_item_etl_transaction_pk ON su_dim_item(etl_transaction_pk);"),
            # Series
            ("idx_su_dim_series_area_code", "CREATE INDEX idx_su_dim_series_area_code ON su_dim_series(area_code);"),
            ("idx_su_dim_series_item_code", "CREATE INDEX idx_su_dim_series_item_code ON su_dim_series(item_code);"),
            ("idx_su_dim_series_survey_pk", "CREATE INDEX idx_su_dim_series_survey_pk ON su_dim_series(survey_pk);"),
            ("idx_su_dim_series_etl_transaction_pk", "CREATE INDEX idx_su_dim_series_etl_transaction_pk ON su_dim_series(etl_transaction_pk);"),
            # FT
            ("idx_su_ft_series_series_pk", "CREATE INDEX idx_su_ft_series_series_pk ON su_ft_series(series_pk);"),
            ("idx_su_ft_series_api_transaction_pk", "CREATE INDEX idx_su_ft_series_api_transaction_pk ON su_ft_series(api_transaction_pk);"),
            ("idx_su_ft_series_etl_transaction_pk", "CREATE INDEX idx_su_ft_series_etl_transaction_pk ON su_ft_series(etl_transaction_pk);"),
            ("idx_su_ft_series_series_yr_mth", "CREATE INDEX idx_su_ft_series_series_yr_mth ON su_ft_series(series_pk, yr, mth);"),

            # cw Steps
            # Area 
            ("idx_cw_dim_area_cwrvey_pk", "CREATE INDEX idx_cw_dim_area_cwrvey_pk ON cw_dim_area(survey_pk);"),
            ("idx_cw_dim_area_etl_transaction_pk", "CREATE INDEX idx_cw_dim_area_etl_transaction_pk ON cw_dim_area(etl_transaction_pk);"),
            # Item
            ("idx_cw_dim_item_cwrvey_pk", "CREATE INDEX idx_cw_dim_item_cwrvey_pk ON cw_dim_item(survey_pk);"),
            ("idx_cw_dim_item_etl_transaction_pk", "CREATE INDEX idx_cw_dim_item_etl_transaction_pk ON cw_dim_item(etl_transaction_pk);"),
            # Series
            ("idx_cw_dim_series_area_code", "CREATE INDEX idx_cw_dim_series_area_code ON cw_dim_series(area_code);"),
            ("idx_cw_dim_series_item_code", "CREATE INDEX idx_cw_dim_series_item_code ON cw_dim_series(item_code);"),
            ("idx_cw_dim_series_cwrvey_pk", "CREATE INDEX idx_cw_dim_series_cwrvey_pk ON cw_dim_series(survey_pk);"),
            ("idx_cw_dim_series_etl_transaction_pk", "CREATE INDEX idx_cw_dim_series_etl_transaction_pk ON cw_dim_series(etl_transaction_pk);"),
            # FT
            ("idx_cw_ft_series_series_pk", "CREATE INDEX idx_cw_ft_series_series_pk ON cw_ft_series(series_pk);"),
            ("idx_cw_ft_series_api_transaction_pk", "CREATE INDEX idx_cw_ft_series_api_transaction_pk ON cw_ft_series(api_transaction_pk);"),
            ("idx_cw_ft_series_etl_transaction_pk", "CREATE INDEX idx_cw_ft_series_etl_transaction_pk ON cw_ft_series(etl_transaction_pk);"),
            ("idx_cw_ft_series_series_yr_mth", "CREATE INDEX idx_cw_ft_series_series_yr_mth ON cw_ft_series(series_pk, yr, mth);"),
            
            # Ln Steps
            # Absn
            ("idx_ln_dim_absn_survey_pk", "CREATE INDEX idx_ln_dim_absn_survey_pk ON ln_dim_absn(survey_pk);"),
            ("idx_ln_dim_absn_etl_transaction_pk", "CREATE INDEX idx_ln_dim_absn_etl_transaction_pk ON ln_dim_absn(etl_transaction_pk);"),
            # Activity
            ("idx_ln_dim_activity_survey_pk", "CREATE INDEX idx_ln_dim_activity_survey_pk ON ln_dim_activity(survey_pk);"),
            ("idx_ln_dim_activity_etl_transaction_pk", "CREATE INDEX idx_ln_dim_activity_etl_transaction_pk ON ln_dim_activity(etl_transaction_pk);"),
            # Ages
            ("idx_ln_dim_ages_survey_pk", "CREATE INDEX idx_ln_dim_ages_survey_pk ON ln_dim_ages(survey_pk);"),
            ("idx_ln_dim_ages_etl_transaction_pk", "CREATE INDEX idx_ln_dim_ages_etl_transaction_pk ON ln_dim_ages(etl_transaction_pk);"),
            # Born
            ("idx_ln_dim_born_survey_pk", "CREATE INDEX idx_ln_dim_born_survey_pk ON ln_dim_born(survey_pk);"),
            ("idx_ln_dim_born_etl_transaction_pk", "CREATE INDEX idx_ln_dim_born_etl_transaction_pk ON ln_dim_born(etl_transaction_pk);"),
            # Cert
            ("idx_ln_dim_cert_survey_pk", "CREATE INDEX idx_ln_dim_cert_survey_pk ON ln_dim_cert(survey_pk);"),
            ("idx_ln_dim_cert_etl_transaction_pk", "CREATE INDEX idx_ln_dim_cert_etl_transaction_pk ON ln_dim_cert(etl_transaction_pk);"),
            # Chld
            ("idx_ln_dim_chld_survey_pk", "CREATE INDEX idx_ln_dim_chld_survey_pk ON ln_dim_chld(survey_pk);"),
            ("idx_ln_dim_chld_etl_transaction_pk", "CREATE INDEX idx_ln_dim_chld_etl_transaction_pk ON ln_dim_chld(etl_transaction_pk);"),
            # Class
            ("idx_ln_dim_class_survey_pk", "CREATE INDEX idx_ln_dim_class_survey_pk ON ln_dim_class(survey_pk);"),
            ("idx_ln_dim_class_etl_transaction_pk", "CREATE INDEX idx_ln_dim_class_etl_transaction_pk ON ln_dim_class(etl_transaction_pk);"),
            # Disa
            ("idx_ln_dim_disa_survey_pk", "CREATE INDEX idx_ln_dim_disa_survey_pk ON ln_dim_disa(survey_pk);"),
            ("idx_ln_dim_disa_etl_transaction_pk", "CREATE INDEX idx_ln_dim_disa_etl_transaction_pk ON ln_dim_disa(etl_transaction_pk);"),
            # Duration
            ("idx_ln_dim_duration_survey_pk", "CREATE INDEX idx_ln_dim_duration_survey_pk ON ln_dim_duration(survey_pk);"),
            ("idx_ln_dim_duration_etl_transaction_pk", "CREATE INDEX idx_ln_dim_duration_etl_transaction_pk ON ln_dim_duration(etl_transaction_pk);"),
            # Education
            ("idx_ln_dim_education_survey_pk", "CREATE INDEX idx_ln_dim_education_survey_pk ON ln_dim_education(survey_pk);"),
            ("idx_ln_dim_education_etl_transaction_pk", "CREATE INDEX idx_ln_dim_education_etl_transaction_pk ON ln_dim_education(etl_transaction_pk);"),
            # Entr
            ("idx_ln_dim_entr_survey_pk", "CREATE INDEX idx_ln_dim_entr_survey_pk ON ln_dim_entr(survey_pk);"),
            ("idx_ln_dim_entr_etl_transaction_pk", "CREATE INDEX idx_ln_dim_entr_etl_transaction_pk ON ln_dim_entr(etl_transaction_pk);"),
            # Expr
            ("idx_ln_dim_expr_survey_pk", "CREATE INDEX idx_ln_dim_expr_survey_pk ON ln_dim_expr(survey_pk);"),
            ("idx_ln_dim_expr_etl_transaction_pk", "CREATE INDEX idx_ln_dim_expr_etl_transaction_pk ON ln_dim_expr(etl_transaction_pk);"),
            # Footnote
            ("idx_ln_dim_footnote_survey_pk", "CREATE INDEX idx_ln_dim_footnote_survey_pk ON ln_dim_footnote(survey_pk);"),
            ("idx_ln_dim_footnote_etl_transaction_pk", "CREATE INDEX idx_ln_dim_footnote_etl_transaction_pk ON ln_dim_footnote(etl_transaction_pk);"),
            # Hheader
            ("idx_ln_dim_hheader_survey_pk", "CREATE INDEX idx_ln_dim_hheader_survey_pk ON ln_dim_hheader(survey_pk);"),
            ("idx_ln_dim_hheader_etl_transaction_pk", "CREATE INDEX idx_ln_dim_hheader_etl_transaction_pk ON ln_dim_hheader(etl_transaction_pk);"),
            # Hour
            ("idx_ln_dim_hour_survey_pk", "CREATE INDEX idx_ln_dim_hour_survey_pk ON ln_dim_hour(survey_pk);"),
            ("idx_ln_dim_hour_etl_transaction_pk", "CREATE INDEX idx_ln_dim_hour_etl_transaction_pk ON ln_dim_hour(etl_transaction_pk);"),
            # Indy
            ("idx_ln_dim_indy_survey_pk", "CREATE INDEX idx_ln_dim_indy_survey_pk ON ln_dim_indy(survey_pk);"),
            ("idx_ln_dim_indy_etl_transaction_pk", "CREATE INDEX idx_ln_dim_indy_etl_transaction_pk ON ln_dim_indy(etl_transaction_pk);"),
            # Jdes
            ("idx_ln_dim_jdes_survey_pk", "CREATE INDEX idx_ln_dim_jdes_survey_pk ON ln_dim_jdes(survey_pk);"),
            ("idx_ln_dim_jdes_etl_transaction_pk", "CREATE INDEX idx_ln_dim_jdes_etl_transaction_pk ON ln_dim_jdes(etl_transaction_pk);"),
            # Lfst
            ("idx_ln_dim_lfst_survey_pk", "CREATE INDEX idx_ln_dim_lfst_survey_pk ON ln_dim_lfst(survey_pk);"),
            ("idx_ln_dim_lfst_etl_transaction_pk", "CREATE INDEX idx_ln_dim_lfst_etl_transaction_pk ON ln_dim_lfst(etl_transaction_pk);"),
            # Look
            ("idx_ln_dim_look_survey_pk", "CREATE INDEX idx_ln_dim_look_survey_pk ON ln_dim_look(survey_pk);"),
            ("idx_ln_dim_look_etl_transaction_pk", "CREATE INDEX idx_ln_dim_look_etl_transaction_pk ON ln_dim_look(etl_transaction_pk);"),
            # Mari
            ("idx_ln_dim_mari_survey_pk", "CREATE INDEX idx_ln_dim_mari_survey_pk ON ln_dim_mari(survey_pk);"),
            ("idx_ln_dim_mari_etl_transaction_pk", "CREATE INDEX idx_ln_dim_mari_etl_transaction_pk ON ln_dim_mari(etl_transaction_pk);"),
            # Mjhs
            ("idx_ln_dim_mjhs_survey_pk", "CREATE INDEX idx_ln_dim_mjhs_survey_pk ON ln_dim_mjhs(survey_pk);"),
            ("idx_ln_dim_mjhs_etl_transaction_pk", "CREATE INDEX idx_ln_dim_mjhs_etl_transaction_pk ON ln_dim_mjhs(etl_transaction_pk);"),
            # Occupation
            ("idx_ln_dim_occupation_survey_pk", "CREATE INDEX idx_ln_dim_occupation_survey_pk ON ln_dim_occupation(survey_pk);"),
            ("idx_ln_dim_occupation_etl_transaction_pk", "CREATE INDEX idx_ln_dim_occupation_etl_transaction_pk ON ln_dim_occupation(etl_transaction_pk);"),
            # Orig
            ("idx_ln_dim_orig_survey_pk", "CREATE INDEX idx_ln_dim_orig_survey_pk ON ln_dim_orig(survey_pk);"),
            ("idx_ln_dim_orig_etl_transaction_pk", "CREATE INDEX idx_ln_dim_orig_etl_transaction_pk ON ln_dim_orig(etl_transaction_pk);"),
            # Pcts
            ("idx_ln_dim_pcts_survey_pk", "CREATE INDEX idx_ln_dim_pcts_survey_pk ON ln_dim_pcts(survey_pk);"),
            ("idx_ln_dim_pcts_etl_transaction_pk", "CREATE INDEX idx_ln_dim_pcts_etl_transaction_pk ON ln_dim_pcts(etl_transaction_pk);"),
            # Race
            ("idx_ln_dim_race_survey_pk", "CREATE INDEX idx_ln_dim_race_survey_pk ON ln_dim_race(survey_pk);"),
            ("idx_ln_dim_race_etl_transaction_pk", "CREATE INDEX idx_ln_dim_race_etl_transaction_pk ON ln_dim_race(etl_transaction_pk);"),
            # Rjnw
            ("idx_ln_dim_rjnw_survey_pk", "CREATE INDEX idx_ln_dim_rjnw_survey_pk ON ln_dim_rjnw(survey_pk);"),
            ("idx_ln_dim_rjnw_etl_transaction_pk", "CREATE INDEX idx_ln_dim_rjnw_etl_transaction_pk ON ln_dim_rjnw(etl_transaction_pk);"),
            # Rnlf
            ("idx_ln_dim_rnlf_survey_pk", "CREATE INDEX idx_ln_dim_rnlf_survey_pk ON ln_dim_rnlf(survey_pk);"),
            ("idx_ln_dim_rnlf_etl_transaction_pk", "CREATE INDEX idx_ln_dim_rnlf_etl_transaction_pk ON ln_dim_rnlf(etl_transaction_pk);"),
            # Rwns
            ("idx_ln_dim_rwns_survey_pk", "CREATE INDEX idx_ln_dim_rwns_survey_pk ON ln_dim_rwns(survey_pk);"),
            ("idx_ln_dim_rwns_etl_transaction_pk", "CREATE INDEX idx_ln_dim_rwns_etl_transaction_pk ON ln_dim_rwns(etl_transaction_pk);"),
            # Seek
            ("idx_ln_dim_seek_survey_pk", "CREATE INDEX idx_ln_dim_seek_survey_pk ON ln_dim_seek(survey_pk);"),
            ("idx_ln_dim_seek_etl_transaction_pk", "CREATE INDEX idx_ln_dim_seek_etl_transaction_pk ON ln_dim_seek(etl_transaction_pk);"),
            # Sexs
            ("idx_ln_dim_sexs_survey_pk", "CREATE INDEX idx_ln_dim_sexs_survey_pk ON ln_dim_sexs(survey_pk);"),
            ("idx_ln_dim_sexs_etl_transaction_pk", "CREATE INDEX idx_ln_dim_sexs_etl_transaction_pk ON ln_dim_sexs(etl_transaction_pk);"),
            # Tdat
            ("idx_ln_dim_tdat_survey_pk", "CREATE INDEX idx_ln_dim_tdat_survey_pk ON ln_dim_tdat(survey_pk);"),
            ("idx_ln_dim_tdat_etl_transaction_pk", "CREATE INDEX idx_ln_dim_tdat_etl_transaction_pk ON ln_dim_tdat(etl_transaction_pk);"),
            # Tlwk
            ("idx_ln_dim_tlwk_survey_pk", "CREATE INDEX idx_ln_dim_tlwk_survey_pk ON ln_dim_tlwk(survey_pk);"),
            ("idx_ln_dim_tlwk_etl_transaction_pk", "CREATE INDEX idx_ln_dim_tlwk_etl_transaction_pk ON ln_dim_tlwk(etl_transaction_pk);"),
            # Vets
            ("idx_ln_dim_vets_survey_pk", "CREATE INDEX idx_ln_dim_vets_survey_pk ON ln_dim_vets(survey_pk);"),
            ("idx_ln_dim_vets_etl_transaction_pk", "CREATE INDEX idx_ln_dim_vets_etl_transaction_pk ON ln_dim_vets(etl_transaction_pk);"),
            # Wkst
            ("idx_ln_dim_wkst_survey_pk", "CREATE INDEX idx_ln_dim_wkst_survey_pk ON ln_dim_wkst(survey_pk);"),
            ("idx_ln_dim_wkst_etl_transaction_pk", "CREATE INDEX idx_ln_dim_wkst_etl_transaction_pk ON ln_dim_wkst(etl_transaction_pk);"),
            # Series
            ("idx_ln_dim_series_absn_code", "CREATE INDEX idx_ln_dim_series_absn_code ON ln_dim_series(absn_code);"),
            ("idx_ln_dim_series_activity_code", "CREATE INDEX idx_ln_dim_series_activity_code ON ln_dim_series(activity_code);"),
            ("idx_ln_dim_series_ages_code", "CREATE INDEX idx_ln_dim_series_ages_code ON ln_dim_series(ages_code);"),
            ("idx_ln_dim_series_born_code", "CREATE INDEX idx_ln_dim_series_born_code ON ln_dim_series(born_code);"),
            ("idx_ln_dim_series_cert_code", "CREATE INDEX idx_ln_dim_series_cert_code ON ln_dim_series(cert_code);"),
            ("idx_ln_dim_series_chld_code", "CREATE INDEX idx_ln_dim_series_chld_code ON ln_dim_series(chld_code);"),
            ("idx_ln_dim_series_class_code", "CREATE INDEX idx_ln_dim_series_class_code ON ln_dim_series(class_code);"),
            ("idx_ln_dim_series_disa_code", "CREATE INDEX idx_ln_dim_series_disa_code ON ln_dim_series(disa_code);"),
            ("idx_ln_dim_series_duration_code", "CREATE INDEX idx_ln_dim_series_duration_code ON ln_dim_series(duration_code);"),
            ("idx_ln_dim_series_education_code", "CREATE INDEX idx_ln_dim_series_education_code ON ln_dim_series(education_code);"),
            ("idx_ln_dim_series_entr_code", "CREATE INDEX idx_ln_dim_series_entr_code ON ln_dim_series(entr_code);"),
            ("idx_ln_dim_series_expr_code", "CREATE INDEX idx_ln_dim_series_expr_code ON ln_dim_series(expr_code);"),
            ("idx_ln_dim_series_footnote_code", "CREATE INDEX idx_ln_dim_series_footnote_code ON ln_dim_series(footnote_code);"),
            ("idx_ln_dim_series_hheader_code", "CREATE INDEX idx_ln_dim_series_hheader_code ON ln_dim_series(hheader_code);"),
            ("idx_ln_dim_series_hour_code", "CREATE INDEX idx_ln_dim_series_hour_code ON ln_dim_series(hour_code);"),
            ("idx_ln_dim_series_indy_code", "CREATE INDEX idx_ln_dim_series_indy_code ON ln_dim_series(indy_code);"),
            ("idx_ln_dim_series_jdes_code", "CREATE INDEX idx_ln_dim_series_jdes_code ON ln_dim_series(jdes_code);"),
            ("idx_ln_dim_series_lfst_code", "CREATE INDEX idx_ln_dim_series_lfst_code ON ln_dim_series(lfst_code);"),
            ("idx_ln_dim_series_look_code", "CREATE INDEX idx_ln_dim_series_look_code ON ln_dim_series(look_code);"),
            ("idx_ln_dim_series_mari_code", "CREATE INDEX idx_ln_dim_series_mari_code ON ln_dim_series(mari_code);"),
            ("idx_ln_dim_series_mjhs_code", "CREATE INDEX idx_ln_dim_series_mjhs_code ON ln_dim_series(mjhs_code);"),
            ("idx_ln_dim_series_occupation_code", "CREATE INDEX idx_ln_dim_series_occupation_code ON ln_dim_series(occupation_code);"),
            ("idx_ln_dim_series_orig_code", "CREATE INDEX idx_ln_dim_series_orig_code ON ln_dim_series(orig_code);"),
            ("idx_ln_dim_series_pcts_code", "CREATE INDEX idx_ln_dim_series_pcts_code ON ln_dim_series(pcts_code);"),
            ("idx_ln_dim_series_race_code", "CREATE INDEX idx_ln_dim_series_race_code ON ln_dim_series(race_code);"),
            ("idx_ln_dim_series_rjnw_code", "CREATE INDEX idx_ln_dim_series_rjnw_code ON ln_dim_series(rjnw_code);"),
            ("idx_ln_dim_series_rnlf_code", "CREATE INDEX idx_ln_dim_series_rnlf_code ON ln_dim_series(rnlf_code);"),
            ("idx_ln_dim_series_rwns_code", "CREATE INDEX idx_ln_dim_series_rwns_code ON ln_dim_series(rwns_code);"),
            ("idx_ln_dim_series_seek_code", "CREATE INDEX idx_ln_dim_series_seek_code ON ln_dim_series(seek_code);"),
            ("idx_ln_dim_series_sexs_code", "CREATE INDEX idx_ln_dim_series_sexs_code ON ln_dim_series(sexs_code);"),
            ("idx_ln_dim_series_tdat_code", "CREATE INDEX idx_ln_dim_series_tdat_code ON ln_dim_series(tdat_code);"),
            ("idx_ln_dim_series_tlwk_code", "CREATE INDEX idx_ln_dim_series_tlwk_code ON ln_dim_series(tlwk_code);"),
            ("idx_ln_dim_series_vets_code", "CREATE INDEX idx_ln_dim_series_vets_code ON ln_dim_series(vets_code);"),
            ("idx_ln_dim_series_wkst_code", "CREATE INDEX idx_ln_dim_series_wkst_code ON ln_dim_series(wkst_code);"),
            ("idx_ln_dim_series_survey_pk", "CREATE INDEX idx_ln_dim_series_survey_pk ON ln_dim_series(survey_pk);"),
            ("idx_ln_dim_series_etl_transaction_pk", "CREATE INDEX idx_ln_dim_series_etl_transaction_pk ON ln_dim_series(etl_transaction_pk);"),
            # FT
            ("idx_ln_ft_series_series_pk", "CREATE INDEX idx_ln_ft_series_series_pk ON ln_ft_series(series_pk);"),
            ("idx_ln_ft_series_api_transaction_pk", "CREATE INDEX idx_ln_ft_series_api_transaction_pk ON ln_ft_series(api_transaction_pk);"),
            ("idx_ln_ft_series_etl_transaction_pk", "CREATE INDEX idx_ln_ft_series_etl_transaction_pk ON ln_ft_series(etl_transaction_pk);"),
            ("idx_ln_ft_series_series_yr_mth", "CREATE INDEX idx_ln_ft_series_series_yr_mth ON ln_ft_series(series_pk, yr, mth);"),

            # CE Steps
            # datatype 
            ("idx_ce_dim_datatype_survey_pk", "CREATE INDEX idx_ce_dim_datatype_survey_pk ON ce_dim_datatype(survey_pk);"),
            ("idx_ce_dim_datatype_etl_transaction_pk", "CREATE INDEX idx_ce_dim_datatype_etl_transaction_pk ON ce_dim_datatype(etl_transaction_pk);"),
            # industry
            ("idx_ce_dim_industry_survey_pk", "CREATE INDEX idx_ce_dim_industry_survey_pk ON ce_dim_industry(survey_pk);"),
            ("idx_ce_dim_industry_etl_transaction_pk", "CREATE INDEX idx_ce_dim_industry_etl_transaction_pk ON ce_dim_industry(etl_transaction_pk);"),
            # supersector
            ("idx_ce_dim_supersector_survey_pk", "CREATE INDEX idx_ce_dim_supersector_survey_pk ON ce_dim_supersector(survey_pk);"),
            ("idx_ce_dim_supersector_etl_transaction_pk", "CREATE INDEX idx_ce_dim_supersector_etl_transaction_pk ON ce_dim_supersector(etl_transaction_pk);"),
            # Series
            ("idx_ce_dim_series_datatype_code", "CREATE INDEX idx_ce_dim_series_datatype_code ON ce_dim_series(data_type_code);"),
            ("idx_ce_dim_series_industry_code", "CREATE INDEX idx_ce_dim_series_industry_code ON ce_dim_series(industry_code);"),
            ("idx_ce_dim_series_supersector_code", "CREATE INDEX idx_ce_dim_series_supersector_code ON ce_dim_series(supersector_code);"),
            ("idx_ce_dim_series_survey_pk", "CREATE INDEX idx_ce_dim_series_survey_pk ON ce_dim_series(survey_pk);"),
            ("idx_ce_dim_series_etl_transaction_pk", "CREATE INDEX idx_ce_dim_series_etl_transaction_pk ON ce_dim_series(etl_transaction_pk);"),
            # FT
            ("idx_ce_ft_series_series_pk", "CREATE INDEX idx_ce_ft_series_series_pk ON ce_ft_series(series_pk);"),
            ("idx_ce_ft_series_api_transaction_pk", "CREATE INDEX idx_ce_ft_series_api_transaction_pk ON ce_ft_series(api_transaction_pk);"),
            ("idx_ce_ft_series_etl_transaction_pk", "CREATE INDEX idx_ce_ft_series_etl_transaction_pk ON ce_ft_series(etl_transaction_pk);"),
            ("idx_ce_ft_series_series_yr_mth", "CREATE INDEX idx_ce_ft_series_series_yr_mth ON ce_ft_series(series_pk, yr, mth);"),

            # SM Steps
            # area 
            ("idx_sm_dim_area_survey_pk", "CREATE INDEX idx_sm_dim_area_survey_pk ON sm_dim_area(survey_pk);"),
            ("idx_sm_dim_area_etl_transaction_pk", "CREATE INDEX idx_sm_dim_area_etl_transaction_pk ON sm_dim_area(etl_transaction_pk);"),
            # datatype 
            ("idx_sm_dim_datatype_survey_pk", "CREATE INDEX idx_sm_dim_datatype_survey_pk ON sm_dim_data_type(survey_pk);"),
            ("idx_sm_dim_datatype_etl_transaction_pk", "CREATE INDEX idx_sm_dim_datatype_etl_transaction_pk ON sm_dim_data_type(etl_transaction_pk);"),
            # industry
            ("idx_sm_dim_industry_survey_pk", "CREATE INDEX idx_sm_dim_industry_survey_pk ON sm_dim_industry(survey_pk);"),
            ("idx_sm_dim_industry_etl_transaction_pk", "CREATE INDEX idx_sm_dim_industry_etl_transaction_pk ON sm_dim_industry(etl_transaction_pk);"),
            # state
            ("idx_sm_dim_state_survey_pk", "CREATE INDEX idx_sm_dim_state_survey_pk ON sm_dim_state(survey_pk);"),
            ("idx_sm_dim_state_etl_transaction_pk", "CREATE INDEX idx_sm_dim_state_etl_transaction_pk ON sm_dim_state(etl_transaction_pk);"),
            # supersector
            ("idx_sm_dim_supersector_survey_pk", "CREATE INDEX idx_sm_dim_supersector_survey_pk ON sm_dim_supersector(survey_pk);"),
            ("idx_sm_dim_supersector_etl_transaction_pk", "CREATE INDEX idx_sm_dim_supersector_etl_transaction_pk ON sm_dim_supersector(etl_transaction_pk);"),
            # Series
            ("idx_sm_dim_series_area_code", "CREATE INDEX idx_sm_dim_series_area_code ON sm_dim_series(area_code);"),
            ("idx_sm_dim_series_datatype_code", "CREATE INDEX idx_sm_dim_series_datatype_code ON sm_dim_series(data_type_code);"),
            ("idx_sm_dim_series_industry_code", "CREATE INDEX idx_sm_dim_series_industry_code ON sm_dim_series(industry_code);"),
            ("idx_sm_dim_series_state_code", "CREATE INDEX idx_sm_dim_series_state_code ON sm_dim_series(state_code);"),
            ("idx_sm_dim_series_supersector_code", "CREATE INDEX idx_sm_dim_series_supersector_code ON sm_dim_series(supersector_code);"),
            ("idx_sm_dim_series_survey_pk", "CREATE INDEX idx_sm_dim_series_survey_pk ON sm_dim_series(survey_pk);"),
            ("idx_sm_dim_series_etl_transaction_pk", "CREATE INDEX idx_sm_dim_series_etl_transaction_pk ON sm_dim_series(etl_transaction_pk);"),
            # FT
            ("idx_sm_ft_series_series_pk", "CREATE INDEX idx_sm_ft_series_series_pk ON sm_ft_series(series_pk);"),
            ("idx_sm_ft_series_api_transaction_pk", "CREATE INDEX idx_sm_ft_series_api_transaction_pk ON sm_ft_series(api_transaction_pk);"),
            ("idx_sm_ft_series_etl_transaction_pk", "CREATE INDEX idx_sm_ft_series_etl_transaction_pk ON sm_ft_series(etl_transaction_pk);"),
            ("idx_sm_ft_series_series_yr_mth", "CREATE INDEX idx_sm_ft_series_series_yr_mth ON sm_ft_series(series_pk, yr, mth);")
            
        ]       
        for index_name, ddl in index_definitions:
            try:
                self.cursor.execute(
                    "SELECT 1 FROM sqlite_master WHERE type='index' AND name=?;",
                    (index_name,)
                )
                if not self.cursor.fetchone():
                    self.cursor.execute(ddl)
                    self.conn.commit()
                    logging.info(f"Created index: {index_name}")
                else:
                    logging.debug(f"Index already exists: {index_name}")
            except Exception as e:
                self.conn.rollback()
                logging.exception(f"Failed to create index: {index_name}")
                raise



