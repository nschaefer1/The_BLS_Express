import pandas as pd
import logging
from datetime import date


# Helper Modules
from utils.base_etl import BaseETL
from utils.db_utils import ETLStepRunner, get_survey_pk
from utils.api_utils import basic_json_get
from utils.sql_utils import read_sql_file


class CUVariableIngestion(BaseETL):

    etl_desc = 'cu_variable_ingestion'
    survey_abb = 'CU'
    
    def __init__(self, db_manager):
        self.db = db_manager
        
        # Starting ETL
        self.etl_step_runner = ETLStepRunner(self.db.cursor, self.etl_desc)
        if not self.etl_step_runner.active:
            logging.warning(f'{self.etl_desc} ineligible for run')
            return
        
        # Grab the primary key of the survey
        self.survey_pk = get_survey_pk(self.db.cursor, self.survey_abb)

    def run_etl(self):
        with self.etl_step_runner as esr:
            # Load variables
            self._var_load('bls_data/surveys/cu/dumps/area.txt', ['area_code', 'area_name'], esr, 'sql/cu/area_seeder.sql')
            self._var_load('bls_data/surveys/cu/dumps/item.txt', ['item_code', 'item_name'], esr, 'sql/cu/item_seeder.sql')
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
        data = pd.read_csv(data_file, sep='\t')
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
        data = pd.read_csv('bls_data/surveys/cu/dumps/series.txt', sep='\t')
        data.columns = [col.strip() for col in data.columns]
        # Filter for monthly loads and the most recent 15 years of data including YTD
        data = data[(data['periodicity_code'] == 'R') & (data['end_year'] >= date.today().year - 14)]
        # Grab the columns we want
        data = data[['series_id', 'series_title', 'area_code', 'item_code', 'base_period']]
        data['survey_pk'] = self.survey_pk
        data['etl_transaction_pk'] = esr.etl_transaction_pk
        # Load into db
        self.db.executemany(read_sql_file('sql/cu/series_seeder.sql'), data)
    
    def _validation(self):
        # Grab any stale records
        stale_records = self.db.execute(read_sql_file('sql/cu/validation.sql'))
        if stale_records:
            df = pd.DataFrame(stale_records)
            df.to_csv('bls_data/stale_records/cu_series_stale.csv', index=False, header=False)