

#################################################################
# Custom Modules
#################################################################
from utils.base_etl import BaseETL
from utils.db_management import DatabaseManager
from utils.sql_utils import read_sql_file
from utils.logger_setup import init_logger

#################################################################
# ETL Modules
#################################################################
from bls_data.surveys.surveys import SurveyListIngestion

#################################################################
# Main ETL Class
#################################################################
class ETL:

    def __init__(self):
        # Starting the logger
        init_logger()
        # Database connection and class
        self.db = DatabaseManager()
        # Run the ETL process
        self.run_etl()
        # Kill DB conn
        self.kill_db_conn()

    def kill_db_conn(self):
        self.db.commit()
        self.db.close()

    def run_etl(self):
        steps = [                       # Insert ETL steps here
            SurveyListIngestion
        ]
        for stepClass in steps:
            step = stepClass(self.db)
            step.run_etl()



#################################################################
# Main Code Body
#################################################################
if __name__ == '__main__':
    etl = ETL()

