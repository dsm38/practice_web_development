# news_analyzer.py
import csv
import sys
import argparse
from collections import defaultdict


def analyze_news_file(file_path):
    """
    Анализирует CSV-файл с новостями и генерирует отчет
    """
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            news_data = list(reader)

    except FileNotFoundError:
        print(f"Ошибка: Файл '{file_path}' не найден.")
        return
    except Exception as e:
        print(f"Ошибка при чтении файла: {e}")
        return

    if not news_data:
        print("Файл не содержит данных.")
        return

    # Анализ данных
    total_news = len(news_data)

    # Поиск новости с максимальным количеством просмотров
    max_views_news = max(news_data, key=lambda x: int(x["views"]))

    # Подсчет новостей по категориям
    category_count = defaultdict(int)
    total_views = 0

    for news in news_data:
        category_count[news["category"]] += 1
        total_views += int(news["views"])

    # Сортировка категорий по убыванию количества новостей
    sorted_categories = sorted(category_count.items(), key=lambda x: x[1], reverse=True)

    # Расчет среднего количества просмотров
    average_views = total_views / total_news if total_news > 0 else 0

    # Вывод отчета
    print("\n" + "=" * 60)
    print("АНАЛИТИЧЕСКИЙ ОТЧЕТ ПО НОВОСТЯМ")
    print("=" * 60)

    print(f"\n1. Общее количество новостей: {total_news}")

    print(f"\n2. Новость с максимальным количеством просмотров:")
    print(f"   Заголовок: {max_views_news['title']}")
    print(f"   Просмотры: {max_views_news['views']}")
    print(f"   Категория: {max_views_news['category']}")
    print(f"   Дата публикации: {max_views_news['publication_date']}")

    print(f"\n3. Количество новостей по категориям (по убыванию):")
    for category, count in sorted_categories:
        print(f"   {category}: {count} новостей")

    print(f"\n4. Среднее количество просмотров на новость: {average_views:.2f}")
    print("\n" + "=" * 60)


def main():
    parser = argparse.ArgumentParser(description="Анализатор новостного CSV-файла")
    parser.add_argument("file_path", help="Путь к CSV-файлу с новостями")

    args = parser.parse_args()

    analyze_news_file(args.file_path)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Использование: python news_analyzer.py <путь_к_файлу>")
        print("Пример: python news_analyzer.py news_data.csv")
        sys.exit(1)

    main()
