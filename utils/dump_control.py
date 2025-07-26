import json

'''Write data to a JSON file'''
def write_json(data, path: str):
    try:
        with open(path, 'w') as f: 
            json.dump(data, f, indent =2)
    except Exception as e:
        print(f'Writing JSON Error: {e}')
        raise

'''Read the json file'''
def read_json(path: str): 
    try:
        with open(path, 'r') as f:
            data = json.load(f)
        return data
    except (FileExistsError, FileNotFoundError) as e:
        print(f'Reading JSON Error: {e}')
        raise

'''Text Dumping'''
def write_txt(data, path: str):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(data)
        


