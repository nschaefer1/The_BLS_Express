from datetime import datetime
import pandas as pd

def etl_log(message: str, path = 'bls_data/etl_log.txt'):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(path, 'a') as f:
        f.write(f'[{timestamp}] {message}\n')

def csv_log(data, path):
    df = pd.DataFrame(data)
    df.to_csv(path, index=False)