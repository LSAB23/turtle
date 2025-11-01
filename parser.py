from validation import validate_object, validate_list
from errors import JsonContainsSpace, JsonExpectError, JsonNotClosedError, JsonStringWasNotOpen, JsonWrongStringSymbol
import decimal
import io

def get_children(txt, start, operand, data, opening=None):
    data = data
    num = 0
    closed  = False
    
    if not opening:
        data = io.StringIO()
        txt_len = len(txt)
        if start+1 == txt_len:
            raise JsonStringWasNotOpen(('" was never opened'))
        for i in txt[start+1:txt_len]:
            num+=1
            if i == operand:
                closed = True
                num+=1
                break
            data.write(i)
        data = data.getvalue()
    else:
        not_this_one = 0
        if start+1 == len(txt):
            return data, 1
        for i in txt[start+1:]:
            num+=1
            if i == opening:
                not_this_one += 1
            if i == operand and not_this_one == 0:
                closed = True
                num+=1
                break
            else:
                if i == operand and not_this_one:
                    not_this_one-=1
            data+=i
            
    if not closed:
        raise JsonNotClosedError((f'{operand}  Not Closed {data}'))
    return data, num

def get_literals(txt, start, expect, change_to):
    data = ''
    num = 0
    delimeter = [',',':']
    for i in txt[start:]:
        if i.isspace():
            raise JsonContainsSpace((f'{expect} cannot contain spaces'))
        if i in delimeter:
            break
        if num > 4:
            raise JsonExpectError((f'Expecting {expect} instead of {data}')) 
        num+=1
        data+=i
    if data != expect:
        raise JsonExpectError((f'Expecting a literal {expect} not {data}'))
    data = change_to
    return data, num


def get_string_data(txt, start):
    data = ''
    data, num = get_children(txt=txt, start=start, operand='"', data=data)
    return data,num

def get_list(txt, start):
    data = ''
    num = 0

    data, num = get_children(txt=txt, start=start, operand=']', data=data, opening='[')
    
    data = main(data)
    data = validate_list(data)

    return data,num

def get_object(txt, start):
    data = ''
    num = 0
    data,num = get_children(txt=txt, start=start, operand='}', data=data, opening='{')
    if data:
        data = main(data)
    else:
        data = {}
    # validate and convert to dict
    data = validate_object(data)
    return data, num

# Literals
def get_null(txt, start):
    data, num = get_literals(txt=txt,start=start, expect='null',change_to=None)
    return data, num

def get_true(txt, start):
    data, num = get_literals(txt=txt,start=start, expect='true',change_to=True)
    return data, num
def get_false(txt, start):
    data, num = get_literals(txt=txt,start=start, expect='false',change_to=False)
    return data, num
# Get Number
def get_number(txt, start):
    data, num = '', 0
    delimeter = [',',':']
    for i in txt[start:]:
        if i.isspace():
            raise JsonContainsSpace(('Number cannot contain spaces'))
        if i in delimeter:
            break
        data+=i
        num+=1
    data = float(decimal.Decimal(data))
    if data.is_integer():
        data = int(data)
    return data, num


def main(txt :str):
    start = 0
    delimeter = [',',':']
    tokens = []
    txt = ' '.join(txt.split())
    while True:
        try:
            char = txt[start]
            if char.isspace():
                start+=1
                continue
            elif char in delimeter:
                start+=1
                tokens.append(char)
                continue
            elif char == '{':
                data,num = get_object(txt, start)
                tokens.append(data)
                start+=num
                continue
            elif char == '[':
                data,num = get_list(txt, start)
                tokens.append(data)
                start+=num
                continue
            elif char == '"':
                data, num = get_string_data(txt, start)
                tokens.append(data)
                start+=num
                continue
            elif char == '}':
                start+=1
                continue
            elif char == ']':
                start+=1
                continue
            elif char == "'":
                raise JsonWrongStringSymbol(("Cannot use ' "))
            elif char == 'n':
                data, num = get_null(txt, start)
                tokens.append(data)
                start+=num
                continue
            elif char == 't':
                data, num = get_true(txt, start)
                tokens.append(data)
                start+=num
                continue            
            elif char == 'f':
                data, num = get_false(txt, start)
                tokens.append(data)
                start+=num
                continue
            elif char in ['1','2','3','4','5','6','7','8','9','0']:
                data, num = get_number(txt, start)
                tokens.append(data)
                start+=num
                continue
            
            start+=1
        
        except IndexError:
            break
    return tokens