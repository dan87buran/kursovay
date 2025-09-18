import json
import logging
import re
from typing import List, Dict, Any
from utils import load_transactions_data

logger = logging.getLogger(__name__)


def simple_search(query: str) -> List[Dict[str, Any]]:
    """
    Простой поиск транзакций по запросу

    Args:
        query: Строка для поиска

    Returns:
        Список найденных транзакций
    """
    try:
        df = load_transactions_data()

        # Ищем в описании и категории
        mask = (
                df['Описание'].str.contains(query, case=False, na=False) |
                df['Категория'].str.contains(query, case=False, na=False)
        )

        results = []
        for _, row in df[mask].iterrows():
            results.append({
                "date": row['Дата операции'].strftime('%Y-%m-%d') if hasattr(row['Дата операции'], 'strftime') else str(
                    row['Дата операции']),
                "amount": round(row['Сумма операции'], 2),
                "category": row.get('Категория', 'Неизвестно'),
                "description": row.get('Описание', ''),
                "status": row.get('Статус', 'Неизвестно')
            })

        logger.info(f"Поиск по запросу '{query}' выполнен, найдено {len(results)} результатов")
        return results

    except Exception as e:
        logger.error(f"Ошибка при выполнении поиска: {e}")
        return []


def phone_number_search() -> List[Dict[str, Any]]:
    """
    Поиск транзакций с телефонными номерами в описании

    Returns:
        Список транзакций с телефонными номерами
    """
    try:
        df = load_transactions_data()

        # Регулярное выражение для поиска телефонных номеров
        phone_pattern = r'(\+7|8)[\s\-]?\(?\d{3}\)?[\s\-]?\d{3}[\s\-]?\d{2}[\s\-]?\d{2}'

        results = []
        for _, row in df.iterrows():
            description = str(row.get('Описание', ''))
            if re.search(phone_pattern, description):
                results.append({
                    "date": row['Дата операции'].strftime('%Y-%m-%d') if hasattr(row['Дата операции'],
                                                                                 'strftime') else str(
                        row['Дата операции']),
                    "amount": round(row['Сумма операции'], 2),
                    "category": row.get('Категория', 'Неизвестно'),
                    "description": description,
                    "status": row.get('Статус', 'Неизвестно')
                })

        logger.info(f"Найдено {len(results)} транзакций с телефонными номерами")
        return results

    except Exception as e:
        logger.error(f"Ошибка при поиске телефонных номеров: {e}")
        return []


def person_transfers_search() -> List[Dict[str, Any]]:
    """
    Поиск переводов физическим лицам

    Returns:
        Список переводов физическим лицам
    """
    try:
        df = load_transactions_data()

        # Регулярное выражение для поиска имен с инициалами
        name_pattern = r'[А-Я][а-я]+\s[А-Я]\.'

        results = []
        for _, row in df.iterrows():
            category = str(row.get('Категория', ''))
            description = str(row.get('Описание', ''))

            if category == 'Переводы' and re.search(name_pattern, description):
                results.append({
                    "date": row['Дата операции'].strftime('%Y-%m-%d') if hasattr(row['Дата операции'],
                                                                                 'strftime') else str(
                        row['Дата операции']),
                    "amount": round(row['Сумма операции'], 2),
                    "category": category,
                    "description": description,
                    "status": row.get('Статус', 'Неизвестно')
                })

        logger.info(f"Найдено {len(results)} переводов физическим лицам")
        return results

    except Exception as e:
        logger.error(f"Ошибка при поиске переводов физическим лицам: {e}")
        return []