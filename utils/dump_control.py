import json
import csv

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
        
'''Text Reading'''
def read_txt(path: str):
    with open(path, 'r') as f:
        return f.read()

'''List of List dumping'''
def lol_dumping(data, path: str):
    with open(path, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerows(data)

'''Text List Dumping'''
def write_txt_list(data, path: str):
    with open(path, 'w') as f:
        for item in data:
            f.write(f"{item}\n")