from datetime import datetime

def etl_log(message: str, path = 'bls_data/etl_log.txt'):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(path, 'a') as f:
        f.write(f'[{timestamp}] {message}\n')