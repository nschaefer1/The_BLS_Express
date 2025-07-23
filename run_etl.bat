@echo off
set PYTHONPATH=.
python bls_data\etl.py > temp.log 2>&1
pause 