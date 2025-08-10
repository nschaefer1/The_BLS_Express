import pandas as pd
import logging
import json
import os
import requests
from datetime import date


# Helper Modules
from utils.base_etl import BaseETL
from utils.date_utils import get_today_as_int
from utils.db_utils import ETLStepRunner, get_survey_pk, get_eligible_series, get_series_pk, update_to_mark_error, update_to_mark_updated
from utils.api_utils import post_multiple_series
from utils.sql_utils import read_sql_file
from utils.txt_utils import write_txt


class LNVariableIngestion(BaseETL):

    etl_desc = 'ln_variable_ingestion'
    survey_abb = 'LN'
    
    def __init__(self, db_manager):
        self.db = db_manager
        self.etl_step_runner = ETLStepRunner(self.db.cursor, self.etl_desc)
        
        # Grab the primary key of the survey
        self.survey_pk = get_survey_pk(self.db.cursor, self.survey_abb)

    def run_etl(self):
        if not self.etl_step_runner.active:
            logging.warning(f'{self.etl_desc} ineligible for run')
            return
        with self.etl_step_runner as esr:
            # Load variables
            self._var_load('bls_data/surveys/ln/dumps/absn.txt', ['absn_code', 'absn_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/activity.txt', ['activity_code', 'activity_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/ages.txt', ['ages_code', 'ages_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/born.txt', ['born_code', 'born_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/cert.txt', ['cert_code', 'cert_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/chld.txt', ['chld_code', 'chld_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/class.txt', ['class_code', 'class_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/disa.txt', ['disa_code', 'disa_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/duration.txt', ['duration_code', 'duration_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/education.txt', ['education_code', 'education_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/entr.txt', ['entr_code', 'entr_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/expr.txt', ['expr_code', 'expr_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/footnote.txt', ['footnote_code', 'footnote_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/hheader.txt', ['hheader_code', 'hheader_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/hour.txt', ['hour_code', 'hour_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/indy.txt', ['indy_code', 'indy_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/jdes.txt', ['jdes_code', 'jdes_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/lfst.txt', ['lfst_code', 'lfst_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/look.txt', ['look_code', 'look_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/mari.txt', ['mari_code', 'mari_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/mjhs.txt', ['mjhs_code', 'mjhs_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/occupation.txt', ['occupation_code', 'occupation_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/orig.txt', ['orig_code', 'orig_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/pcts.txt', ['pcts_code', 'pcts_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/race.txt', ['race_code', 'race_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/rjnw.txt', ['rjnw_code', 'rjnw_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/rnlf.txt', ['rnlf_code', 'rnlf_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/rwns.txt', ['rwns_code', 'rwns_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/seek.txt', ['seek_code', 'seek_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/sexs.txt', ['sexs_code', 'sexs_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/tdat.txt', ['tdat_code', 'tdat_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/tlwk.txt', ['tlwk_code', 'tlwk_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/vets.txt', ['vets_code', 'vets_text'], esr)
            self._var_load('bls_data/surveys/ln/dumps/wkst.txt', ['wkst_code', 'wkst_text'], esr)

            # Load Series
            self._series_load(esr)       
            # Validation
            self._validation()
            logging.info(f'{self.etl_desc} ETL Process Complete')   

    def _var_load(self,
                  data_file,
                  columns_selected,
                  esr):
        # Grab the data
        data = pd.read_csv(data_file, sep='\t', keep_default_na = False, dtype=str)
        # Strip column names
        data.columns = [col.strip() for col in data.columns]
        # Grab the columns the dev wants and prep for load
        data = data[columns_selected]
        data['survey_pk'] = self.survey_pk
        data['etl_transaction_pk'] = esr.etl_transaction_pk
        # Query Writing
        table_name = f'ln_dim_{os.path.basename(data_file).split(".")[0]}'
        sql_query = f'''
            insert into {table_name}
            (
                {columns_selected[0]},
                {columns_selected[1]},
                survey_pk,
                etl_transaction_pk
            )
            values (?,?,?,?) on conflict ({columns_selected[0]}) do nothing;'''
        # Load into the database (can pass this in as dataframe, db helper handles itertuples)
        self.db.executemany(sql_query, data)

    def _series_load(self, esr):
        # Grab data
        data = pd.read_csv('bls_data/surveys/ln/dumps/series.txt', sep='\t', keep_default_na = False, dtype=str)
        data.columns = [col.strip() for col in data.columns]
        # Filter for monthly loads and the most recent 15 years of data including YTD
        data = data[(data['end_year'].astype(int) >= date.today().year - 14) & (data['periodicity_code'] == 'M')]
        # Grab the columns we want
        data = data[['series_id', 
                     'series_title', 
                     'absn_code',
                     'activity_code',
                     'ages_code',
                     'born_code',
                     'cert_code',
                     'chld_code',
                     'class_code',
                     'disa_code',
                     'duration_code',
                     'education_code',
                     'entr_code',
                     'expr_code',
                     'footnote_codes',
                     'hheader_code',
                     'hour_code',
                     'indy_code',
                     'jdes_code',
                     'lfst_code',
                     'look_code',
                     'mari_code',
                     'mjhs_code',
                     'occupation_code',
                     'orig_code',
                     'pcts_code',
                     'race_code',
                     'rjnw_code',
                     'rnlf_code',
                     'rwns_code',
                     'seek_code',
                     'sexs_code',
                     'tdat_code',
                     'tlwk_code',
                     'vets_code',
                     'wkst_code'
                     ]]
        data['survey_pk'] = self.survey_pk
        data['etl_transaction_pk'] = esr.etl_transaction_pk
        # Load into db
        self.db.executemany(read_sql_file('sql/ln/series_seeder.sql'), data)
    
    def _validation(self):
        # Grab any stale records
        stale_records = self.db.execute(read_sql_file('sql/ln/validation.sql'))
        if stale_records:
            for row in stale_records:
                series_pk = row[0]
                update_to_mark_error(self.db.cursor, 'ln_dim_series', 'Missing Mapping', series_pk)
            self.db.commit()
            logging.warning(f'{self.etl_desc} has {len(stale_records)} series marked inactive due to mapping issues')
            df = pd.DataFrame(stale_records)
            df.to_csv('bls_data/stale_records/ln_series_stale.csv', index=False, header=False)


class LNSeriesETL(BaseETL):

    etl_desc = 'ln_series_etl'
    api_desc = 'bls_private'
    survey_abb = 'LN'

    def __init__(self, db_manager):
        self.db = db_manager
        self.etl_step_runner = ETLStepRunner(self.db.cursor, self.etl_desc, self.api_desc)

        # Grab the primary key of the survey
        self.survey_pk = get_survey_pk(self.db.cursor, self.survey_abb)

    def run_etl(self):
        if not self.etl_step_runner.active:
            logging.warning(f'{self.etl_desc} ineligible for run')
            return
        with self.etl_step_runner as esr:
            series_ids = get_eligible_series(self.db.cursor, self.survey_pk)
            # First Pass
            failed_ids = []
            for i in range(0, len(series_ids), 50):
                batch = series_ids[i:i+50]
                esr.check_limits()
                series_dataframes, invalid_series, status_code = post_multiple_series(batch)
                esr.log_api_request(status_code)
                self._validation(series_dataframes, status_code)
                failed_ids.extend(invalid_series)
                self._load(series_dataframes, esr)
                logging.info(f'First Pass of {self.etl_desc} ETL {i/len(series_ids):.1%} complete')
            # Second Pass
            complete_fail = []
            for i in range(0, len(failed_ids), 50):
                batch = failed_ids[i:i+50]
                esr.check_limits()
                series_dataframes, invalid_series, status_code = post_multiple_series(batch)
                esr.log_api_request(status_code)
                self._validation(series_dataframes, status_code)
                complete_fail.extend(invalid_series)
                self._load(series_dataframes, esr)
                logging.info(f'Second Pass of {self.etl_desc} ETL {i/len(failed_ids):.1%} complete')
            
            if complete_fail:
                self._mark_errors(complete_fail)
                self.db.commit()
                logging.error(f'{self.etl_desc} ETL Process Complete with {len(complete_fail)} series failure')
                write_txt(complete_fail, 'bls_data/ln_failed_loads.txt')
            else:
                self.db.commit()
                logging.info(f'{self.etl_desc} ETL Process Complete')

    def _validation(self, series_dataframes, status_code):
        if status_code != 200:
            logging.critical(f'Failure status code [{status_code}] in [{self.etl_desc}] from [{self.api_desc}]')
            raise Exception(f'Failure status code [{status_code}] in [{self.etl_desc}] from [{self.api_desc}]')
        if not series_dataframes:
            logging.critical(f'No data returned in {self.etl_desc} from {self.api_desc}')
            raise Exception(f'No data returned in {self.etl_desc} from {self.api_desc}')
        
    def _load(self, series_dataframes, esr):
        for series_id, df in series_dataframes.items():
            series_pk = get_series_pk(self.db.cursor, 'ln_dim_series', series_id.strip())
            df['series_pk'] = series_pk
            df['api_transaction_pk'] = esr.api_transaction_pk
            df['etl_transaction_pk'] = esr.etl_transaction_pk
            self.db.executemany(read_sql_file('sql/ln/ft_insert.sql'), df)
            update_to_mark_updated(self.db.cursor, 'ln_dim_series', get_today_as_int(), series_pk)
    
    def _mark_errors(self, fails):
        for item in fails:
            series_pk = get_series_pk(self.db.cursor, 'ln_dim_series', item.strip())
            update_to_mark_error(self.db.cursor, 'ln_dim_series', 'Failed Series Pull', series_pk)
    
                
    