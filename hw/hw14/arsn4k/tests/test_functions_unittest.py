import unittest
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
import functions_with_errors as f

class TestFunctions(unittest.TestCase):

    def setUp(self):
        self.name = "Arsen"
        self.min_char = "A"
        self.max_char = "n"
        self.two_chars = "en"
        self.no_letter = "f"
        self.dict_1 = {"name": "Arsen"}
        self.dict_2 = {"age": 28}
        self.name_dict = {"name": "Anhelina"}
        self.dict_1_copy = self.dict_1.copy()
        self.dict_2_copy = self.dict_2.copy()

    def test_greeting_by_name(self):
        self.assertEqual(f.greeting_by_name(self.name), "Hello Arsen!")

    def test_get_symbol_position(self):
        self.assertEqual(f.get_symbol_position(self.name, self.min_char), 1)
        self.assertEqual(f.get_symbol_position(self.name, self.max_char), 5)
        self.assertEqual(f.get_symbol_position(self.name, self.two_chars),"Error! Symbol can be string with only one letter")
        self.assertEqual(f.get_symbol_position(self.name, self.no_letter), "Not found")

    def test_merge(self):
        self.assertEqual(f.merge(self.dict_1, self.dict_2), {"name": "Arsen", "age": 28} )
        self.assertDictEqual(self.dict_1, self.dict_1_copy)
        self.assertDictEqual(self.dict_2, self.dict_2_copy)
        self.assertEqual(f.merge(self.dict_1, self.name_dict), {"name": "Anhelina"})
        self.assertEqual(f.merge({}, {}), {})


if __name__ == "__main__":
    unittest.main()
    


