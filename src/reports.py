import pandas as pd
import json
import logging
from datetime import datetime, timedelta
from typing import Dict, Any, Optional
from utils import load_transactions_data

logger = logging.getLogger(__name__)


def report_decorator(filename=None):
    """
    Декоратор для записи результатов отчета в файл

    Args:
        filename: Имя файла для сохранения результатов
    """

    def decorator(func):
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)

            # Генерируем имя файла, если не предоставлено
            if filename is None:
                report_filename = f"{func.__name__}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            else:
                report_filename = filename

            # Сохраняем результат в файл
            try:
                with open(report_filename, 'w', encoding='utf-8') as f:
                    json.dump(result, f, ensure_ascii=False, indent=2)
                logger.info(f"Отчет сохранен в файл: {report_filename}")
            except Exception as e:
                logger.error(f"Ошибка при сохранении отчета: {e}")

            return result

        return wrapper

    return decorator


@report_decorator()
def spending_by_category(category: str, date: Optional[str] = None) -> Dict[str, Any]:
    """
    Анализ трат по категории за последние 3 месяца

    Args:
        category: Категория для анализа
        date: Дата отсчета (по умолчанию текущая дата)

    Returns:
        Словарь с анализом трат по категории
    """
    try:
        df = load_transactions_data()

        # Преобразуем дату
        if date is None:
            date_obj = datetime.now()
        else:
            date_obj = datetime.strptime(date, '%Y-%m-%d')

        # Вычисляем даты начала и конца периода (3 месяца)
        end_date = date_obj
        start_date = end_date - timedelta(days=90)

        # Фильтруем данные
        df['Дата операции'] = pd.to_datetime(df['Дата операции'])
        mask = (df['Дата операции'] >= start_date) & (df['Дата операции'] <= end_date)
        df_filtered = df[mask]

        # Фильтруем по категории
        df_category = df_filtered[df_filtered['Категория'] == category]

        # Анализируем данные
        total_spent = df_category[df_category['Сумма операции'] < 0]['Сумма операции'].sum() * -1
        avg_spent = df_category[df_category['Сумма операции'] < 0]['Сумма операции'].mean() * -1
        transaction_count = len(df_category)

        # Группируем по месяцам
        df_category['Месяц'] = df_category['Дата операции'].dt.to_period('M')
        monthly_data = df_category.groupby('Месяц')['Сумма операции'].agg(['sum', 'count']).reset_index()
        monthly_data['sum'] = monthly_data['sum'] * -1

        # Формируем ответ
        response = {
            "category": category,
            "period": {
                "start": start_date.strftime('%Y-%m-%d'),
                "end": end_date.strftime('%Y-%m-%d')
            },
            "total_spent": round(total_spent, 2),
            "average_spent": round(avg_spent, 2) if not pd.isna(avg_spent) else 0,
            "transaction_count": transaction_count,
            "monthly_data": [
                {
                    "month": str(row['Месяц']),
                    "total_spent": round(row['sum'], 2),
                    "transaction_count": row['count']
                }
                for _, row in monthly_data.iterrows()
            ]
        }

        logger.info(f"Отчет по категории '{category}' успешно сгенерирован")
        return response

    except Exception as e:
        logger.error(f"Ошибка при генерации отчета по категории: {e}")
        return {"error": str(e)}