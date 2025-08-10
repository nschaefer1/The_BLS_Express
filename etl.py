

#################################################################
# Custom Modules
#################################################################
from utils.db_management import DatabaseManager
from utils.logger_setup import init_logger

#################################################################
# ETL Modules
#################################################################
from bls_data.surveys.surveys import SurveyListIngestion
# Consumer Price Index Series
from bls_data.surveys.cu.cu import CUVariableIngestion, CUSeriesETL
from bls_data.surveys.ap.ap import APVariableIngestion, APSeriesETL
from bls_data.surveys.su.su import SUVariableIngestion, SUSeriesETL
from bls_data.surveys.cw.cw import CWVariableIngestion, CWSeriesETL
from bls_data.surveys.ln.ln import LNVariableIngestion, LNSeriesETL
from bls_data.surveys.ce.ce import CEVariableIngestion, CESeriesETL
from bls_data.surveys.sm.sm import SMVariableIngestion, SMSeriesETL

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
            SurveyListIngestion,
            CUVariableIngestion,
            CUSeriesETL,
            APVariableIngestion,
            APSeriesETL,
            SUVariableIngestion,
            SUSeriesETL,
            CWVariableIngestion,
            CWSeriesETL,
            LNVariableIngestion,
            LNSeriesETL,
            CEVariableIngestion,
            CESeriesETL,
            SMVariableIngestion,
            SMSeriesETL
        ]
        for StepClass in steps:
            step = StepClass(self.db)
            step.run_etl()



#################################################################
# Main Code Body
#################################################################
if __name__ == '__main__':
    etl = ETL()

