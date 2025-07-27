import json

'''Write data to a JSON file'''
def write_json(data, path: str):
    with open(path, 'w') as f: 
        json.dump(data, f, indent =2)

'''Read the json file'''
def read_json(path: str): 
    with open(path, 'r') as f:
        data = json.load(f)
    return data

'''Text Dumping'''
def write_txt(data, path: str):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(data)
        


