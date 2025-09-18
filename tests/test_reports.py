from src.reports import spending_by_category


def test_spending_by_category():
    # Тестируем отчет по категории
    result = spending_by_category("Супермаркеты", "2023-01-15")

    # Проверяем, что возвращается словарь
    assert isinstance(result, dict)

    # Проверяем наличие обязательных полей
    assert "category" in result
    assert "period" in result
    assert "total_spent" in result
    assert "average_spent" in result
    assert "transaction_count" in result
    assert "monthly_data" in result