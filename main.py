import json
import textwrap
from secrets import choice
from nodes import JsonList, JsonObject, JsonString, JsonDelimeter
# txt = '''
#    {
#    "hello": "world
#    }
# '''
txt = '''
{
 "4": {
     "title": "example glossary",
     "GlossDiv": {
         "title": "S",
         "GlossList": {
             "GlossEntry": {
                 "ID": "SGML",
                 "SortAs": "SGML",
                 "GlossTerm": "Standard Generalized Markup Language",
                 "Acronym": "SGML",
                 "Abbrev": "ISO 8879:1986",
                 "GlossDef": {
                     "para": "A meta-markup language, used to create markup languages such as DocBook.",
                     "GlossSeeAlso": ["GML", "XML"]
                 },
                 "GlossSee": "markup"
             }
         }
     }
 
}
'''


class JsonParser:
    def __init__(self):
        self.current_str = False
        self.tag = None
        self.data = ''
        self.current = None
        self.tag_objects = {
            '{': JsonObject,
            '[': JsonList,
            '"': JsonString,
            'deli':JsonDelimeter
        }
        self.tree = []
        # self.prev = None

    def loads(self, text):
        text = textwrap.dedent(text)
        for char in text:
            if char.isspace():
                if self.current_str:
                    pass
                else:
                    continue
            if char in ['{','"','[']:
                self.tag = char
                if char == '"':
                    if self.current_str:
                        self.handle_end()
                        continue
                    else:
                        self.handle_start()
                        self.current_str = True
                        continue
                self.handle_start()
                continue

            if char in ['}', ']']:
                self.tag = char
                self.handle_end()
                continue
            if char in [',',':','EOF']:
                # print('dele')
                self.handle_delemeter(char)
                continue
            self.handle_data(char)

        print(self.tree)
        for i in self.tree:
            if i == JsonList():
                print(i.data)
            # if i == JsonObject():
            #     print(i.children,'jsonobject')
            #     continue
            # elif i == JsonDelimeter():
            #     print(i.obj_type, 'dels')
            #     continue
            # else:
            #     print(i.data, i.ended,'data')
            #     continue
        # print(f'text: {txt}, obj: {obj}, lst: {lst}', self.tree)



    def handle_start(self):
        # print('start',self.tag, self.data)
        self.current = self.tag_objects.get(self.tag)()
        # self.current.ended = False
        self.tree.append(self.current)
        # self.current._id = choice(['a','b','c'])

    def handle_end(self):
        self.data = ''
        obj_type = self.current.obj_type
        if obj_type == self.tag:
            self.current.ended = True
        else:
            self.backtrack(self.tag)
        self.current_str = False

    def handle_delemeter(self, char):
        self.current = self.tag_objects.get('deli')()
        self.current.obj_type = char
        self.tree.append(self.current)
        
        # print('delemeter')
    def backtrack(self, obj_type):
        for i in self.tree[:-1]:
            if i.obj_type == obj_type:
                i.ended = True

    def handle_data(self, data):
        self.data+=data
        if self.tag == '"':
            self.current.data = self.data
        elif self.tag == '[':
            self.current.data.append(self.data)

p = JsonParser()
p.loads(txt)
# print(json.loads(txt))



















