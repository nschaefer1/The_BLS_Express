

'''Text Dumping'''
def write_txt(data, path: str):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(data)
        
'''Text Reading'''
def read_txt(path: str):
    with open(path, 'r') as f:
        return f.read()