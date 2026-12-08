import functions
import functions_with_errors


def test_greeting_by_name(module):
    assert module.greeting_by_name("Alice") == "Hello Alice!"


def test_symbol_incorrect(module):
    expected = "Error! Symbol can be string with only one letter"
    assert module.get_symbol_position("hello", "ll") == expected


def test_symbol_success(module):
    assert module.get_symbol_position("hello", "e") == 2


def test_symbol_not_found(module):
    assert module.get_symbol_position("hello", "x") == "Not found"


def test_merge_dict1_immutability(module):
    dict1 = {"a": 1}
    module.merge(dict1, {"b": 2})
    assert dict1 == {"a": 1}


def test_merge_dict2_immutability(module):
    dict2 = {"b": 2}
    module.merge({"a": 1}, dict2)
    assert dict2 == {"b": 2}


def test_merge(module):
    assert module.merge({"a": 1, "b": 2}, {"b": 3}) == {"a": 1, "b": 3}


TESTS = [
    ("greeting_by_name(name)", test_greeting_by_name),
    ("get_symbol_position(text, symbol) when symbol incorrect", test_symbol_incorrect),
    ("get_symbol_position(text, symbol) with success", test_symbol_success),
    ("get_symbol_position(text, symbol) when symbol was not found", test_symbol_not_found),
    ("merge(dict1, dict2) dict1 immutability", test_merge_dict1_immutability),
    ("merge(dict1, dict2) dict2 immutability", test_merge_dict2_immutability),
    ("merge(dict1, dict2)", test_merge),
]


def run_tests(module):
    print(f"\n{module.__name__}:")
    for description, test in TESTS:
        try:
            test(module)
            result = "Passed"
        except AssertionError:
            result = "Failed"
        print(f"Test {description} is {result}")


if __name__ == "__main__":
    run_tests(functions)
    run_tests(functions_with_errors)
