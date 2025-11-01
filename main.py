from parser import main
import io

def load(file: io.FileIO):
    data = file.read()
    return loads(data) 
    
def loads(json_string:str):
    data = main(json_string)
    if not data:
        return {}
    if len(data) > 1:
        raise Exception(('Extra data at the end of the file'))
    return data[0]

if __name__ == '__main__':
    txt = '''
    {
    "hello" : "world"
    }
    '''
    print(loads(txt))