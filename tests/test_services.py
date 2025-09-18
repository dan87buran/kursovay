from src.services import simple_search


def test_simple_search():
    # Тестируем простой поиск
    results = simple_search("test")

    # Проверяем, что возвращается список
    assert isinstance(results, list)