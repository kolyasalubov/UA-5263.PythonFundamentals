
import pytest

import functions
import functions_with_errors


# Two modules to test
modules = [
    pytest.param(functions, id="functions"),
    pytest.param(functions_with_errors, id="functions_with_errors"),
]


# =====================================
# Tests for greeting_by_name()
# =====================================

@pytest.mark.parametrize("module", modules)
@pytest.mark.parametrize(
    "name, expected",
    [
        ("John", "Hello John!"),
        ("Alice", "Hello Alice!"),
        ("", "Hello !"),
        ("John Smith", "Hello John Smith!"),
        ("123", "Hello 123!"),
        ("Іван", "Hello Іван!"),
    ]
)
def test_greeting_by_name(module, name, expected):
    assert module.greeting_by_name(name) == expected


# =====================================
# Tests for get_symbol_position()
# =====================================

@pytest.mark.parametrize("module", modules)
@pytest.mark.parametrize(
    "text, symbol, expected",
    [
        ("Hello", "H", 1),
        ("Hello", "o", 5),
        ("Hello", "l", 3),
        ("Hello", "z", "Not found"),
        ("Hello", "ll", "Error! Symbol can be string with only one letter"),
        ("", "a", "Not found"),
        ("Hello", "", 1),
        ("a", "a", 1),
        ("12345", "3", 3),
        ("Привіт", "и", 3),
    ]
)
def test_get_symbol_position(module, text, symbol, expected):
    assert module.get_symbol_position(text, symbol) == expected


# =====================================
# Tests for merge()
# =====================================

@pytest.mark.parametrize("module", modules)
@pytest.mark.parametrize(
    "dict1, dict2, expected",
    [
        ({"a": 1}, {"b": 2}, {"a": 1, "b": 2}),
        ({"a": 1}, {"a": 2}, {"a": 2}),
        ({}, {"a": 1}, {"a": 1}),
        ({"a": 1}, {}, {"a": 1}),
        ({}, {}, {}),
        (
            {"a": 1, "b": 2},
            {"c": 3, "d": 4},
            {"a": 1, "b": 2, "c": 3, "d": 4}
        ),
    ]
)
def test_merge(module, dict1, dict2, expected):
    original_dict1 = dict1.copy()
    original_dict2 = dict2.copy()

    result = module.merge(dict1, dict2)

    assert result == expected

    # Original dictionaries must not be modified
    assert dict1 == original_dict1
    assert dict2 == original_dict2

    # Result must be a new dictionary
    assert result is not dict1
