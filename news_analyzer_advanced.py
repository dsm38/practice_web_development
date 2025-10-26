# news_analyzer_advanced.py
import csv
import sys
import argparse
from collections import defaultdict
from datetime import datetime


class NewsAnalyzer:
    def __init__(self, file_path):
        self.file_path = file_path
        self.news_data = []
        self.load_data()

    def load_data(self):
        """Загрузка и валидация данных из CSV-файла"""
        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                self.news_data = []

                for row in reader:
                    # Валидация данных
                    try:
                        row["views"] = int(row["views"])
                        # Проверка формата даты
                        datetime.strptime(row["publication_date"], "%Y-%m-%d")
                        self.news_data.append(row)
                    except ValueError as e:
                        print(f"Предупреждение: Пропущена некорректная запись - {e}")
                        continue

        except FileNotFoundError:
            raise FileNotFoundError(f"Файл '{self.file_path}' не найден")
        except Exception as e:
            raise Exception(f"Ошибка при чтении файла: {e}")

    def get_total_news_count(self):
        """Общее количество новостей"""
        return len(self.news_data)

    def get_most_viewed_news(self):
        """Новость с максимальным количеством просмотров"""
        if not self.news_data:
            return None
        return max(self.news_data, key=lambda x: x["views"])

    def get_news_by_category(self):
        """Количество новостей по категориям"""
        category_count = defaultdict(int)
        for news in self.news_data:
            category_count[news["category"]] += 1
        return sorted(category_count.items(), key=lambda x: x[1], reverse=True)

    def get_average_views(self):
        """Среднее количество просмотров"""
        if not self.news_data:
            return 0
        total_views = sum(news["views"] for news in self.news_data)
        return total_views / len(self.news_data)

    def generate_report(self):
        """Генерация полного отчета"""
        if not self.news_data:
            print("Нет данных для анализа.")
            return

        total_news = self.get_total_news_count()
        most_viewed = self.get_most_viewed_news()
        categories = self.get_news_by_category()
        avg_views = self.get_average_views()

        # Форматированный вывод
        report = [
            "\n" + "=" * 70,
            "ПОЛНЫЙ АНАЛИТИЧЕСКИЙ ОТЧЕТ ПО НОВОСТЯМ",
            "=" * 70,
            f"\n📊 ОБЩАЯ СТАТИСТИКА:",
            f"   • Всего новостей: {total_news}",
            f"   • Среднее количество просмотров: {avg_views:.2f}",
            f"\n🔥 САМАЯ ПОПУЛЯРНАЯ НОВОСТЬ:",
            f"   • Заголовок: {most_viewed['title']}",
            f"   • Просмотры: {most_viewed['views']:,}".replace(",", " "),
            f"   • Категория: {most_viewed['category']}",
            f"   • Дата: {most_viewed['publication_date']}",
            f"\n📈 РАСПРЕДЕЛЕНИЕ ПО КАТЕГОРИЯМ:",
        ]

        for category, count in categories:
            percentage = (count / total_news) * 100
            report.append(f"   • {category}: {count} ({percentage:.1f}%)")

        report.extend(
            [
                f"\n📅 ДИАПАЗОН ДАТ:",
                f"   • Самая ранняя: {min(news['publication_date'] for news in self.news_data)}",
                f"   • Самая поздняя: {max(news['publication_date'] for news in self.news_data)}",
                "=" * 70,
            ]
        )

        print("\n".join(report))


def main():
    parser = argparse.ArgumentParser(
        description="Расширенный анализатор новостного CSV-файла",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Примеры использования:
  python news_analyzer_advanced.py news_data.csv
  python news_analyzer_advanced.py /path/to/your/news_file.csv
        """,
    )
    parser.add_argument("file_path", help="Путь к CSV-файлу с новостями")

    if len(sys.argv) != 2:
        parser.print_help()
        sys.exit(1)

    args = parser.parse_args()

    try:
        analyzer = NewsAnalyzer(args.file_path)
        analyzer.generate_report()
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
