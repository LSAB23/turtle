from main import load, loads
from errors import JsonBadStartTag, JsonContainsSpace, JsonDelimeterError, JsonExpectError,JsonKeyAlreadyExist, JsonNotClosedError, JsonStringWasNotOpen, JsonWrongStringSymbol
import unittest
import tempfile

class TestJson(unittest.TestCase): 
    def test_list(self):
        json_text = '''
        {
        "list" : ["lst",1,"end",2]
        }
        '''
        data = loads(json_text)
        self.assertEqual(data['list'], ['lst',1,'end',2])

    def test_objects(self):
        json_text = '''
        {
        "object" : 
        {
        "tobj":"test object"
        }
        }
        '''
        data = loads(json_text)
        self.assertEqual(data['object']['tobj'], 'test object')

    def test_list_nesting(self):
        json_text = '''
        {
        "list nesting": ["first",["second", ["third"]]]
        }
        '''
        data = loads(json_text)
        lst = data['list nesting']
        expect = ['first', ['second', ['third']]]

        self.assertEqual(lst, expect)
    
    def test_object_nesting(self):
        json_text = '''
        {
        "object": {
        "first": {"second": "sec"},
        "third": {"third": {"third":"third"}}
        }
        }
        '''
        data = loads(json_text)
        expected = {
        "object": {
        "first": {"second": "sec"},
        "third": {"third": {"third":"third"}}
        }
        }
        self.assertDictEqual(data, expected)


    def test_strings(self):
        json_text = '''
        {
        "string": "testing strings"
        }
        '''
        data = loads(json_text)
        self.assertEqual(data['string'], 'testing strings')
    
    def test_interger(self):
        json_text = '''
        {
        "integer": 12345567
        }
        '''
        data = loads(json_text)
        self.assertEqual(data['integer'], 12345567)
    
    def test_decimals(self):
        json_text = '''
        {
        "floats": 12345.567
        }
        '''
        data = loads(json_text)
        self.assertEqual(data['floats'], 12345.567)
    
    def test_e_in_numbers(self):
        json_text = '''
        {
        "e": 1e10
        }
        '''
        data = loads(json_text)
        self.assertEqual(data['e'], 10000000000)

    def test_literals(self):
        json_text = '''
        {
        "true" : true,
        "false" : false,
        "null": null 
        }
        '''
        data = loads(json_text)
        self.assertTrue(data['true'])
        self.assertFalse(data['false'])
        self.assertIsNone(data['null'])

    def test_string_parsing(self):
        json_text = '''
        {
        "hello" : "world",
        "testing" : "string parsing"
        }
        '''
        data = loads(json_text)
        self.assertEqual(data['hello'], 'world')
        self.assertEqual(data['testing'], 'string parsing')

    def test_file(self):
        file_data = '''{"greetings":"hello", "list": ["one", 2, "three"]}'''
        json_file = tempfile.TemporaryFile(mode='w+')
        with json_file as f:
            f.write(file_data)
            f.seek(0)
            data = load(f)
        expected = {'greetings': 'hello', 'list': ['one', 2, 'three']}
        self.assertEqual(data, expected)

        
class TestJsonErrors(unittest.TestCase):
    def test_bad_start_tag(self):
        json_text = '''{
        4: "hello"
        }
        '''
        self.assertRaises(JsonBadStartTag, loads, (json_text))
    def test_literals_containing_spaces(self):
        json_text = '''
        {
        "true": tru e:
        }
        '''
        self.assertRaises(JsonContainsSpace ,loads, (json_text))

    def test_numbers_containing_spaces(self):
        json_text = '''
        {
        "number": 1 1
        }
        '''
        self.assertRaises(JsonContainsSpace, loads, (json_text))
    
    def test_delimeter_error(self):
        json_text = '''
        {
        "number" 11
        }
        '''
        self.assertRaises(JsonDelimeterError, loads, (json_text))
        json_text = '''{"list": ["hello" "world"]}'''
        self.assertRaises(JsonDelimeterError, loads, (json_text))

    def test_expect_errors(self):
        json_text = '''
        {
        "null": "hello",
        }
        '''
        self.assertRaises(JsonExpectError, loads, (json_text))
    
    def test_duplicate_keys(self):
        json_text = '''
        {
        "onekey": "hello",
        "onekey": "hello"
        }
        '''
        self.assertRaises(JsonKeyAlreadyExist, loads, (json_text))
        
    def test_not_closed(self):
        json_text = '''
        {
        "hello": "world",
        
        '''
        self.assertRaises(JsonNotClosedError, loads, (json_text))
    
    def test_string_not_open(self):
        json_text = '''
        {
        "hello": world"
        }
        '''
        self.assertRaises(JsonStringWasNotOpen, loads, (json_text))
    
    def test_single_quotes(self):
        json_text = '''
        {
        "hello": 'world'
        }
        '''
        self.assertRaises(JsonWrongStringSymbol, loads, (json_text))
        

if __name__ == '__main__':
    unittest.main()