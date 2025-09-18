import pandas as pd
import json
import logging
from datetime import datetime, timedelta
from typing import Dict, Any, List
from utils import (
    load_transactions_data,
    load_user_settings,
    get_currency_rates,
    get_stock_prices,
    filter_transactions_by_date,
    get_greeting_by_time
)

logger = logging.getLogger(__name__)


def main_page(datetime_str: str) -> Dict[str, Any]:
    """
    Генерирует JSON-ответ для главной страницы

    Args:
        datetime_str: Строка с датой и временем в формате YYYY-MM-DD HH:MM:SS

    Returns:
        JSON-ответ для главной страницы
    """
    try:
        # Парсим дату
        dt = datetime.strptime(datetime_str, '%Y-%m-%d %H:%M:%S')

        # Получаем приветствие
        greeting = get_greeting_by_time(dt)

        # Загружаем данные
        df = load_transactions_data()
        user_settings = load_user_settings()

        # Фильтруем данные за текущий месяц
        start_of_month = dt.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        df_filtered = filter_transactions_by_date(df, start_of_month.strftime('%Y-%m-%d'), datetime_str.split()[0])

        # Анализируем данные по картам
        cards_data = []
        if 'Номер карты' in df_filtered.columns:
            for card in df_filtered['Номер карты'].unique():
                if pd.notna(card):
                    card_df = df_filtered[df_filtered['Номер карты'] == card]
                    total_spent = card_df[card_df['Сумма операции'] < 0]['Сумма операции'].sum() * -1
                    cashback = total_spent * 0.01  # 1% кешбэк

                    cards_data.append({
                        "last_digits": str(card)[-4:],
                        "total_spent": round(total_spent, 2),
                        "cashback": round(cashback, 2)
                    })

        # Топ-5 транзакций по сумме платежа
        top_transactions = []
        if not df_filtered.empty:
            top_5 = df_filtered.nlargest(5, 'Сумма операции')
            for _, row in top_5.iterrows():
                top_transactions.append({
                    "date": row['Дата операции'].strftime('%d.%m.%Y') if hasattr(row['Дата операции'],
                                                                                 'strftime') else str(
                        row['Дата операции']),
                    "amount": round(row['Сумма операции'], 2),
                    "category": row.get('Категория', 'Неизвестно'),
                    "description": row.get('Описание', '')
                })

        # Получаем курсы валют и цены акций
        currency_rates = get_currency_rates(user_settings.get('user_currencies', []))
        stock_prices = get_stock_prices(user_settings.get('user_stocks', []))

        # Формируем ответ
        response = {
            "greeting": greeting,
            "cards": cards_data,
            "top_transactions": top_transactions,
            "currency_rates": currency_rates,
            "stock_prices": stock_prices
        }

        logger.info("Главная страница успешно сгенерирована")
        return response

    except Exception as e:
        logger.error(f"Ошибка при генерации главной страницы: {e}")
        return {"error": str(e)}