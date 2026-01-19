from main import list_to_set

def test_list_to_set_removes_duplicates():
    data = [1, 2, 2, 3, 4, 4]
    result = list_to_set(data)
    assert result == {1, 2, 3, 4}

def test_list_to_set_returns_set():
    data = [1, 1, 1]
    result = list_to_set(data)
    assert isinstance(result, set)
