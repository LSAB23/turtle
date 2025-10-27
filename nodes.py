from dataclasses import dataclass

@dataclass(eq=False)
class JsonObject:
    obj_type = '}'
    parent = None
    children = []
    ended = False
    after = ''
    def get_data(self):
        print(self.children)
        self.validate()
        # print('children',self.children)
        # for i in self.children:
        #     print(i.get_data())
        d = {}
        start = 0
        prev = None
        # for child in self.children:
        #     print(child)
        #     if start == 0:
        #         prev = child.get_data()
        #     if start == 2:
        #         d[prev] = child.get_data()
        #     start+=1
        # print(d)

        return 'object'
    def validate(self):
        # string ':' [string, list, object]
        current = 0
        start = True
        required = [JsonList().obj_type, JsonObject().obj_type, JsonString().obj_type]
        start_deli = ':'
        end_deli = ','
        # return
        if not self.ended:
            raise Exception('Tag not closed')
        
        if self.children[0].obj_type not in required or self.children[-1].obj_type not in required:
            data = self.children[0]
            if self.children[-1].obj_type not in required:
                data = self.children[-1]
            raise Exception(f'Expecting a string, list, obj or number not "{data.obj_type}"')
        
        # if lenght_of_children%2 != 1:
        #     if can find stuff easily but the error will be generic
        #     raise Exception('missing or extra delimeter')
        
        for child in self.children:
            print(child, current)
            # if current == 1:
            #     if start:
            #         if child.obj_type != start_deli:
            #             raise Exception(f'Expected {start_deli} but got {child.obj_type}')
            #         start = False
            #     else:
            #         if child.obj_type != end_deli:
            #             raise Exception(f'Expected {end_deli} but got {child.obj_type} {child}')
            #         start = True
            
            current+=1
            if current > 1:
                current = 0

        
        

@dataclass
class JsonString:
    obj_type = '"'
    parent =None
    data = ''
    ended = False
    after = []
    def get_data(self):
        self.validate()

        return str(self.data)
    def validate(self):
        if not self.ended:
            raise Exception('Tag not closed')

@dataclass(eq=False)
class JsonList:
    obj_type = ']'
    parent = None
    data = []
    children = []
    ended = False
    after = []
    def get_data(self):
        if self.parent:
            print('has parent list')
        return 'list'
    def validate(self):
        pass

@dataclass
class JsonDelimeter:
    obj_type = None
    ended = None
    parent = None
    def get_data(self):
        return 'delimeter'
    def validate(self):
        pass
