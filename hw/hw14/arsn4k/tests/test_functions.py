import functions as f

def test_greeting_by_name():
    assert f.greeting_by_name("Arsen") == "Hello Arsen!"

def test_get_symbol_position():
    assert f.get_symbol_position("Arsen", "A") == 1
    assert f.get_symbol_position("Arsen", "n") == 5
    assert f.get_symbol_position("Arsen", "en") == "Error! Symbol can be string with only one letter"
    assert f.get_symbol_position("Arsen", "f") == "Not found"

def test_merge():
    dict_1 = {"name": "Arsen"}
    dict_2 = {"age": 28}
    dict_1_copy = dict_1.copy()
    dict_2_copy = dict_2.copy()
    assert f.merge(dict_1, dict_2) == {"name": "Arsen", "age": 28}
    assert dict_1 == dict_1_copy
    assert dict_2 == dict_2_copy
    assert f.merge({"name": "Arsen"}, {"name": "Anhelina"}) == {"name": "Anhelina"}
    assert f.merge({}, {}) == {}

test_greeting_by_name()
test_get_symbol_position()
test_merge()