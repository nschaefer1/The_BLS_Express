import pandas as pd
import logging
import json
import requests
from datetime import date


# Helper Modules
from utils.base_etl import BaseETL
from utils.date_utils import get_today_as_int
from utils.db_utils import ETLStepRunner, get_survey_pk, get_eligible_series, get_series_pk, update_to_mark_error, update_to_mark_updated
from utils.api_utils import post_multiple_series
from utils.sql_utils import read_sql_file
from utils.txt_utils import write_txt


class SMVariableIngestion(BaseETL):

    etl_desc = 'sm_variable_ingestion'
    survey_abb = 'SM'
    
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
            self._var_load('bls_data/surveys/sm/dumps/area.txt', ['area_code', 'area_name'], esr, 'sql/sm/area_seeder.sql')
            self._var_load('bls_data/surveys/sm/dumps/data_type.txt', ['data_type_code', 'data_type_text'], esr, 'sql/sm/data_type_seeder.sql')
            self._var_load('bls_data/surveys/sm/dumps/industry.txt', ['industry_code', 'industry_name'], esr, 'sql/sm/industry_seeder.sql')
            self._var_load('bls_data/surveys/sm/dumps/state.txt', ['state_code', 'state_name'], esr, 'sql/sm/state_seeder.sql')
            self._var_load('bls_data/surveys/sm/dumps/supersector.txt', ['supersector_code', 'supersector_name'], esr, 'sql/sm/supersector_seeder.sql')
            # Load Series
            self._series_load(esr)       
            # Validation
            self._validation()
            logging.info(f'{self.etl_desc} ETL Process Complete')   

    def _var_load(self,
                  data_file,
                  columns_selected,
                  esr,
                  seeder_path):
        # Grab the data
        data = pd.read_csv(data_file, sep='\t', dtype=str, keep_default_na = False)
        # Strip column names
        data.columns = [col.strip() for col in data.columns]
        # Grab the columns the dev wants and prep for load
        data = data[columns_selected]
        data['survey_pk'] = self.survey_pk
        data['etl_transaction_pk'] = esr.etl_transaction_pk
        # Load into the database (can pass this in as dataframe, db helper handles itertuples)
        self.db.executemany(read_sql_file(seeder_path), data)

    def _series_load(self, esr):
        # Grab data
        data = pd.read_csv('bls_data/surveys/sm/dumps/series.txt', sep='\t', dtype=str, keep_default_na = False)
        data.columns = [col.strip() for col in data.columns]
        # Filter for monthly loads and the most recent 15 years of data including YTD
        data = data[(data['end_year'].astype(int) >= date.today().year - 14)]
        # Grab the columns we want
        data = data[['series_id', 'area_code', 'data_type_code', 'industry_code', 'state_code', 'supersector_code']]
        data['survey_pk'] = self.survey_pk
        data['etl_transaction_pk'] = esr.etl_transaction_pk
        # Load into db
        self.db.executemany(read_sql_file('sql/sm/series_seeder.sql'), data)
    
    def _validation(self):
        # Grab any stale records
        stale_records = self.db.execute(read_sql_file('sql/sm/validation.sql'))
        if stale_records:
            for row in stale_records:
                series_pk = row[0]
                update_to_mark_error(self.db.cursor, 'sm_dim_series', 'Missing Mapping', series_pk)
            self.db.commit()
            logging.warning(f'{self.etl_desc} has {len(stale_records)} series marked inactive due to mapping issues')
            df = pd.DataFrame(stale_records)
            df.to_csv('bls_data/stale_records/sm_series_stale.csv', index=False, header=False)


class SMSeriesETL(BaseETL):

    etl_desc = 'sm_series_etl'
    api_desc = 'bls_private'
    survey_abb = 'SM'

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
                write_txt(complete_fail, 'bls_data/sm_failed_loads.txt')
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
            series_pk = get_series_pk(self.db.cursor, 'sm_dim_series', series_id.strip())
            df['series_pk'] = series_pk
            df['api_transaction_pk'] = esr.api_transaction_pk
            df['etl_transaction_pk'] = esr.etl_transaction_pk
            self.db.executemany(read_sql_file('sql/sm/ft_insert.sql'), df)
            update_to_mark_updated(self.db.cursor, 'sm_dim_series', get_today_as_int(), series_pk)
    
    def _mark_errors(self, fails):
        for item in fails:
            series_pk = get_series_pk(self.db.cursor, 'sm_dim_series', item.strip())
            update_to_mark_error(self.db.cursor, 'sm_dim_series', 'Failed Series Pull', series_pk)
    
                
    