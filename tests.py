from main import load, loads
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
    pass
if __name__ == '__main__':
    unittest.main()