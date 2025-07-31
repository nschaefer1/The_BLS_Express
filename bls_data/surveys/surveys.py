import pandas as pd
import logging


# Helper Modules
from utils.base_etl import BaseETL
from utils.db_utils import ETLStepRunner
from utils.api_utils import basic_json_get
from utils.json_utils import write_json, read_json
from utils.sql_utils import read_sql_file


class SurveyListIngestion(BaseETL):

    etl_desc = 'survey_list_ingestion'
    api_desc = 'bls_public'
    
    def __init__(self, db_manager):
        self.db = db_manager
        self.etl_step_runner = ETLStepRunner(self.db.cursor, self.etl_desc, self.api_desc)

    def run_etl(self):
        if not self.etl_step_runner.active:
            logging.warning(f'{self.etl_desc} ineligible for run')
            return
        # Check limits
        with self.etl_step_runner as esr:
            #################################################################
            # Extract
            #################################################################
            # Check the current pull limits with this API
            esr.check_limits()
            # Grab the data 
            data, status_code = basic_json_get('https://api.bls.gov/publicAPI/v2/surveys')
            # Log the API request
            esr.log_api_request(status_code)
            # Check the status code of the response
            if status_code != 200:
                logging.critical(f'Failure status code [{status_code}] in [{self.etl_desc}] from [{self.api_desc}]')
                raise Exception(f'Failure status code [{status_code}] in [{self.etl_desc}] from [{self.api_desc}]')
            if data is None:
                logging.critical(f'No data returned in {self.etl_desc} from {self.api_desc}')
                raise Exception(f'No data returned in {self.etl_desc} from {self.api_desc}')
            #################################################################
            # Transform
            #################################################################
            data = data['Results']['survey']
            data = pd.DataFrame(data)[['survey_abbreviation', 'survey_name']]
            data.columns=['abb', 'survey']

            data['api_transaction_pk'] = esr.api_transaction_pk
            data['etl_transaction_pk'] = esr.etl_transaction_pk
            
            data = [tuple(tup) for tup in data.itertuples(index=False, name=None)]
            #################################################################
            # Load
            #################################################################
            self.db.executemany(read_sql_file('sql/surveys/survey_seeder.sql'), data)
            self.db.commit()
            logging.info(f'{self.etl_desc} ETL Process Complete')      

        