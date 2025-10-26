# generate_news_data.py
import csv
import random
from datetime import datetime, timedelta

categories = [
    "Политика",
    "Экономика",
    "Технологии",
    "Спорт",
    "Культура",
    "Наука",
    "Здоровье",
]


def generate_news_data(filename, num_records=100):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["id", "title", "category", "views", "publication_date"])

        start_date = datetime(2024, 1, 1)

        for i in range(1, num_records + 1):
            news_id = i
            category = random.choice(categories)
            title = f"Новость {i} в категории {category}"
            views = random.randint(100, 100000)

            # Случайная дата в пределах года
            random_days = random.randint(0, 365)
            pub_date = start_date + timedelta(days=random_days)
            publication_date = pub_date.strftime("%Y-%m-%d")

            writer.writerow([news_id, title, category, views, publication_date])


if __name__ == "__main__":
    generate_news_data("news_data.csv", 100)
    print("Тестовые данные созданы в файле news_data.csv")
