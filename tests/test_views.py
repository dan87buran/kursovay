from datetime import datetime
from src.views import main_page


def test_main_page():
    # Тестируем функцию главной страницы
    result = main_page("2023-01-15 12:00:00")

    # Проверяем, что возвращается словарь
    assert isinstance(result, dict)

    # Проверяем наличие обязательных полей
    assert "greeting" in result
    assert "cards" in result
    assert "top_transactions" in result
    assert "currency_rates" in result
    assert "stock_prices" in result