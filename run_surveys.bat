@echo off
set PYTHONPATH=.
python bls_data\surveys\surveys.py > temp.log 2>&1
pause