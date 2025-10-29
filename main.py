import json
from parser import main
import io

def load(file: io.BytesIO):
    data = file.read()
    return loads(data) 
    
def loads(json_string:str):
    data = main(json_string)
    if not data:
        return {}
    if len(data) > 1:
        raise Exception(('Extra data at the end of the file'))
    return data[0]


