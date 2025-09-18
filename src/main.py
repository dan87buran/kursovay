import json
import logging
from datetime import datetime
import views
from services import simple_search, phone_number_search, person_transfers_search
from reports import spending_by_category

logger = logging.getLogger(__name__)


def main():
    """
    Основная функция приложения
    """
    try:
        print("Добро пожаловать в систему анализа банковских транзакций!")

        while True:
            print("\nВыберите действие:")
            print("1. Просмотр главной страницы")
            print("2. Поиск транзакций")
            print("3. Поиск телефонных номеров")
            print("4. Поиск переводов физическим лицам")
            print("5. Отчет по тратам по категории")
            print("6. Выход")

            choice = input("Ваш выбор: ").strip()

            if choice == "1":
                # Главная страница
                datetime_str = input("Введите дату и время (YYYY-MM-DD HH:MM:SS): ").strip()
                result = views.main_page(datetime_str)
                print(json.dumps(result, ensure_ascii=False, indent=2))

            elif choice == "2":
                # Поиск транзакций
                query = input("Введите запрос для поиска: ").strip()
                results = simple_search(query)
                print(f"Найдено {len(results)} результатов:")
                for i, result in enumerate(results, 1):
                    print(
                        f"{i}. {result['date']} - {result['amount']} - {result['category']} - {result['description']}")

            elif choice == "3":
                # Поиск телефонных номеров
                results = phone_number_search()
                print(f"Найдено {len(results)} транзакций с телефонными номерами:")
                for i, result in enumerate(results, 1):
                    print(
                        f"{i}. {result['date']} - {result['amount']} - {result['category']} - {result['description']}")

            elif choice == "4":
                # Поиск переводов физическим лицам
                results = person_transfers_search()
                print(f"Найдено {len(results)} переводов физическим лицам:")
                for i, result in enumerate(results, 1):
                    print(
                        f"{i}. {result['date']} - {result['amount']} - {result['category']} - {result['description']}")

            elif choice == "5":
                # Отчет по тратам по категории
                category = input("Введите категорию для анализа: ").strip()
                date = input("Введите дату отсчета (YYYY-MM-DD) или оставьте пустым для текущей даты: ").strip()
                if not date:
                    result = spending_by_category(category)
                else:
                    result = spending_by_category(category, date)
                print(json.dumps(result, ensure_ascii=False, indent=2))

            elif choice == "6":
                print("До свидания!")
                break

            else:
                print("Неверный выбор. Попробуйте снова.")

    except Exception as e:
        logger.error(f"Ошибка в основном приложении: {e}")
        print(f"Произошла ошибка: {e}")


if __name__ == "__main__":
    main()