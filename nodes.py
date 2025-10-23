from dataclasses import dataclass

@dataclass
class JsonObject:
    obj_type = '}'
    parent = None
    children = []
    ended = False
    after = []

@dataclass
class JsonString:
    obj_type = '"'
    parent =None
    data = ''
    ended = False
    after = []

@dataclass
class JsonList:
    obj_type = ']'
    parent = None
    data = []
    ended = False
    after = []

@dataclass
class JsonDelimeter:
    obj_type = None
    ended = None
