from errors import JsonDelimeterError, JsonExpectError, JsonBadStartTag, JsonKeyAlreadyExist
CAN_NOT_START_OR_END = [',', ':', ']','[', '{','}']
def validate_object(data):
    data_dict = {}
    if not data:
        return data_dict
    check_start_and_end(data)
    if not isinstance(data[0], str):
        raise JsonBadStartTag((f'Cannot start with {type(data[0])}'))
    lenght = len(data)
    start = True
    _start = ':'
    _end = ','
    for d in range(1,lenght,2):
        _data = data[d]
        if start:
            if _data != _start:
                raise JsonDelimeterError((f'Expected {_start}'))
            start = False
            cur_key = data[d-1]
            try:
                data_dict[cur_key]
                raise JsonKeyAlreadyExist((f'Key "{cur_key}" already exist'))
            except KeyError:
                pass
            data_dict[cur_key] = data[d+1]

        else:
            if _data != _end:
                raise JsonExpectError((f'Expected {_end} but got {_data}'))
            start = True
            start = True
    
    return data_dict
    

    
def validate_list(data):
    data_list = []
    if not data:
        return data_list
    check_start_and_end(data)
    lenght = len(data)
    for i in range(1, lenght,2):
        if data[i] != ',':
            raise JsonDelimeterError((f'No commas between list values {data}'))
    if ',' in data:
        data = remove_commas(data)
    return data

def remove_commas(data):
    data.remove(',')
    if ',' in data:
        remove_commas(data)
    return data 

def check_start_and_end(data):
    if data[0] in CAN_NOT_START_OR_END:
        raise JsonBadStartTag((f'Cannot start with {data[0]}'))
    if data[-1] in CAN_NOT_START_OR_END:
        raise JsonExpectError((f'Cannot End with {data[-1]}'))