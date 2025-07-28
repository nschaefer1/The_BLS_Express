eligiblity = False

#################################################################
# Checks
#################################################################
from bls_data.surveys.surveys import survey_elig_report
if survey_elig_report():
    eligiblity = True

from bls_data.surveys.cu.cu import cu_elig_report
if cu_elig_report():
    eligiblity = True

#################################################################
# Report
#################################################################
if eligiblity:
    print('ETL Eligible')
else:
    print('No ETL Eligible Pull')
