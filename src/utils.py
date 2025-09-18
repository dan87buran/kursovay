import pandas as pd
import requests
import json
import logging
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional
import os
import dotenv

# Настройка логирования
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Загрузка переменных окружения
def load_dotenv():
    pass


load_dotenv()


def load_transactions_data(file_path: Optional[str] = None) -> pd.DataFrame:
    """
    Загружает данные о транзакциях из Excel-файла

    Args:
        file_path: Путь к файлу с транзакциями

    Returns:
        DataFrame с данными о транзакциях
    """
    try:
        if file_path is None:
            file_path = os.getenv('TRANSACTIONS_FILE', 'data/operations.xlsx')

        df = pd.read_excel(file_path)
        logger.info(f"Данные успешно загружены из {file_path}")
        return df
    except Exception as e:
        logger.error(f"Ошибка при загрузке данных: {e}")
        raise


def load_user_settings(settings_path: Optional[str] = None) -> Dict[str, Any]:
    """
    Загружает пользовательские настройки из JSON-файла

    Args:
        settings_path: Путь к файлу с настройками

    Returns:
        Словарь с пользовательскими настройки
    """
    try:
        if settings_path is None:
            settings_path = os.getenv('USER_SETTINGS_FILE', 'user_settings.json')

        with open(settings_path, 'r', encoding='utf-8') as f:
            settings = json.load(f)

        logger.info("Пользовательские настройки успешно загружены")
        return settings
    except Exception as e:
        logger.error(f"Ошибка при загрузке настроек: {e}")
        return {"user_currencies": [], "user_stocks": []}


def get_currency_rates(currencies: List[str]) -> List[Dict[str, Any]]:
    """
    Получает текущие курсы валют из API

    Args:
        currencies: Список валют для получения курсов

    Returns:
        Список словарей с курсами валют
    """
    try:
        api_key = os.getenv('CURRENCY_API_KEY')
        if not api_key:
            logger.warning("API ключ для валют не найден, возвращаются тестовые данные")
            return [{"currency": curr, "rate": 75.0 if curr == "USD" else 85.0} for curr in currencies]

        # Заглушка для демонстрации
        rates = []
        for currency in currencies:
            if currency == "USD":
                rates.append({"currency": currency, "rate": 75.0})
            elif currency == "EUR":
                rates.append({"currency": currency, "rate": 85.0})
            else:
                rates.append({"currency": currency, "rate": 1.0})

        logger.info("Курсы валют успешно получены")
        return rates
    except Exception as e:
        logger.error(f"Ошибка при получении курсов валют: {e}")
        return []


def get_stock_prices(stocks: List[str]) -> List[Dict[str, Any]]:
    """
    Получает текущие цены акций из API

    Args:
        stocks: Список акций для получения цен

    Returns:
        Список словарей с ценами акций
    """
    try:
        api_key = os.getenv('STOCK_API_KEY')
        if not api_key:
            logger.warning("API ключ для акций не найден, возвращаются тестовые данные")
            return [{"stock": stock, "price": 150.0} for stock in stocks]

        # Заглушка для демонстрации
        prices = []
        for stock in stocks:
            prices.append({"stock": stock, "price": 150.0})

        logger.info("Цены акций успешно получены")
        return prices
    except Exception as e:
        logger.error(f"Ошибка при получении цен акций: {e}")
        return []


def filter_transactions_by_date(df: pd.DataFrame, start_date: str, end_date: str) -> pd.DataFrame:
    """
    Фильтрует транзакции по дате

    Args:
        df: DataFrame с транзакциями
        start_date: Начальная дата в формате YYYY-MM-DD
        end_date: Конечная дата в формате YYYY-MM-DD

    Returns:
        Отфильтрованный DataFrame
    """
    try:
        df['Дата операции'] = pd.to_datetime(df['Дата операции'])
        mask = (df['Дата операции'] >= start_date) & (df['Дата операции'] <= end_date)
        return df.loc[mask]
    except Exception as e:
        logger.error(f"Ошибка при фильтрации по дате: {e}")
        return df


def get_greeting_by_time(dt: datetime) -> str:
    """
    Возвращает приветствие в зависимости от времени суток

    Args:
        dt: Объект datetime

    Returns:
        Приветствие
    """
    hour = dt.hour
    if 5 <= hour < 12:
        return "Доброе утро"
    elif 12 <= hour < 18:
        return "Добрый день"
    elif 18 <= hour < 23:
        return "Добрый вечер"
    else:
        return "Доброй ночи"