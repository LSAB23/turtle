import json
from validation import validate_object, validate_list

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
                # data+=i
                closed = True
                num+=1
                break
            else:
                if i == operand and not_this_one:
                    not_this_one-=1
            data+=i
            
    if not closed:
        raise Exception((f'{operand}  Not Closed {data}'))
    else:
        # data = data[0:-1]
        pass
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
    
    data = main(data, 'get list')
    data = validate_list(data)

    return data,num

def get_object(txt, start):
    data = ''
    num = 0
    data,num = get_children(txt=txt, start=start, operand='}', data=data, opening='{')
    if data:
        data = main(data, called='get object')
    else:
        data = {}
    # validate and convert to dict
    data = validate_object(data)
    return data, num



def main(txt :str, called = None):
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
            start+=1

        except IndexError as e:
            # print('ended', e)
            break
    return tokens
if __name__ == '__main__':
    txt = '''
{
  "result":
    [
    {"message": "Hello, Domingo!","name": {"first": "Ila"}}
    ],
   "new data": "hello world"
}
'''
    print(main(txt)[0] == json.loads(txt))
    # print(json.loads(txt))

