import json
import requests

#################################################################
# JSON Controls
#################################################################

    
def write_json(data, path: str):
    with open(path, 'w') as f: 
        json.dump(data, f, indent =2)

def read_json(path: str): 
    with open(path, 'r') as f:
        data = json.load(f)
    return data   

