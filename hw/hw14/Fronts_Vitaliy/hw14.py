import unittest

# Для перевірки робочого модуля:
from functions import greeting_by_name, get_symbol_position, merge

# Для перевірки модуля з помилками розкоментувати рядок нижче (а верхній закоментувати):
# from functions_with_errors import greeting_by_name, get_symbol_position, merge


class TestFunctions(unittest.TestCase):

    def test_greeting_by_name(self):
        self.assertEqual(greeting_by_name("Petro"), "Hello Petro!")

    def test_get_symbol_position_incorrect_symbol(self):
        self.assertEqual(
            get_symbol_position("Python", "th"),
            "Error! Symbol can be string with only one letter"
        )

    def test_get_symbol_position_success(self):
        self.assertEqual(get_symbol_position("Python", "y"), 2)

    def test_get_symbol_position_not_found(self):
        self.assertEqual(get_symbol_position("Python", "z"), "Not found")

    def test_merge_result(self):
        dict1 = {"a": 1, "b": 2}
        dict2 = {"b": 3, "c": 4}
        self.assertEqual(merge(dict1, dict2), {"a": 1, "b": 3, "c": 4})

    def test_merge_dict1_immutability(self):
        dict1 = {"a": 1, "b": 2}
        dict2 = {"b": 3, "c": 4}
        merge(dict1, dict2)
        self.assertEqual(dict1, {"a": 1, "b": 2})

    def test_merge_dict2_immutability(self):
        dict1 = {"a": 1, "b": 2}
        dict2 = {"b": 3, "c": 4}
        merge(dict1, dict2)
        self.assertEqual(dict2, {"b": 3, "c": 4})


if __name__ == "__main__":
    unittest.main()

'''Як на мене з pytest виглядає гармонійніше'''
# import pytest

# # Для перевірки робочого модуля:
# from functions import greeting_by_name, get_symbol_position, merge

# # Для перевірки модуля з помилками розкоментувати рядок нижче (а верхній закоментувати):
# # from functions_with_errors import greeting_by_name, get_symbol_position, merge


# def test_greeting_by_name():
#     assert greeting_by_name("Petro") == "Hello Petro!"


# def test_get_symbol_position_incorrect_symbol():
#     assert (
#         get_symbol_position("Python", "th")
#         == "Error! Symbol can be string with only one letter"
#     )


# def test_get_symbol_position_success():
#     assert get_symbol_position("Python", "y") == 2


# def test_get_symbol_position_not_found():
#     assert get_symbol_position("Python", "z") == "Not found"


# def test_merge_result():
#     dict1 = {"a": 1, "b": 2}
#     dict2 = {"b": 3, "c": 4}
#     assert merge(dict1, dict2) == {"a": 1, "b": 3, "c": 4}


# def test_merge_dict1_immutability():
#     dict1 = {"a": 1, "b": 2}
#     dict2 = {"b": 3, "c": 4}
#     merge(dict1, dict2)
#     assert dict1 == {"a": 1, "b": 2}


# def test_merge_dict2_immutability():
#     dict1 = {"a": 1, "b": 2}
#     dict2 = {"b": 3, "c": 4}
#     merge(dict1, dict2)
#     assert dict2 == {"b": 3, "c": 4}