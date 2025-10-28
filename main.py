import json
from validation import validate_object, validate_list
import decimal

def get_children(txt, start, operand, data, opening=None):
    data = data
    num = 0
    closed  = False
    
    if not opening:
        for i in txt[start+1:len(txt)]:
            num+=1
            if i == operand:
                closed = True
                num+=1
                break
            data+=i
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
        raise Exception((f'{operand}  Not Closed {data}'))
    return data, num

def get_literals(txt, start, expect, change_to):
    data = ''
    num = 0
    delimeter = [',',':']
    for i in txt[start:]:
        if i.isspace():
            raise Exception((f'{expect} cannot contain spaces'))
        if i in delimeter:
            break
        num+=1
        data+=i
    if data != expect:
        raise Exception((f'Expecting a literal {expect} not {data}'))
    data = change_to
    return data, num


def get_string_data(txt, start):
    data = ''
    if start+1 == len(txt):
        return data, 1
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
            raise Exception(('Number cannot contain spaces'))
        if i in delimeter:
            break
        data+=i
        num+=1
    data = float(decimal.Decimal(data))
    
    return data, num
def main(txt :str):
    start = 0
    delimeter = [',',':','EOF']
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
                raise Exception(("Cannot use ' "))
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
        
        except IndexError as e:
            break
    return tokens
if __name__ == '__main__':
    txt = '''
    {
    "result": [
        {
            "message": "Hello, Domingo! Your order number is: #22",
            "phoneNumber": "1-826-218-0553 x87590",
            "phoneVariation": "+90 357 281 10 61",
            "status": "active",
            "name": {
                "first": "Ila",
                "middle": "Dakota",
                "last": "Mohr"
            },
            "username": "Ila-Mohr",
            "password": "8eU5IWHJYMiqeg4",
            "emails": [
                "Ozella99@example.com",
                "Joan_OConnell@example.com"
            ],
            "location": {
                "street": "67848 Towne Ranch",
                "city": "Roycetown",
                "state": "Arizona",
                "country": "Sierra Leone",
                "zip": "09321",
                "coordinates": {
                    "latitude": "17.1824",
                    "longitude": "17.0425"
                }
            },
            "website": "https://able-garlic.com",
            "domain": "aggressive-commerce.name",
            "job": {
                "title": "Internal Metrics Supervisor",
                "descriptor": "Dynamic",
                "area": "Implementation",
                "type": "Director",
                "company": "Koelpin Group"
            },
            "creditCard": {
                "number": "4604220841378",
                "cvv": "557",
                "issuer": "discover"
            },
            "uuid": "fd79f31e-6989-44a2-9012-4c8ed41d4e9b",
            "objectId": "68fd7fd88350a095eb129d67"
        }
    ]
}
    '''
    print(main(txt)[0] == json.loads(txt))
    # print(json.loads(txt))

