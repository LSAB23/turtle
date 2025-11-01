
class JsonDelimeterError(Exception):
    pass

class JsonNotClosedError(Exception):
    pass

class JsonExpectError(Exception):
    pass

class JsonContainsSpace(Exception):
    pass

class JsonBadStartTag(Exception):
    pass

class JsonKeyAlreadyExist(Exception):
    pass

class JsonStringWasNotOpen(Exception):
    pass

class JsonWrongStringSymbol(Exception):
    pass