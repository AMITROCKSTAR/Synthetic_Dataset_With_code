from faker import Faker
import csv
import random

fake = Faker()

with open("menu_items.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["id", "item", "price", "is_active"])
    for i in range(2000):
        writer.writerow([
            i+1,
            fake.word().capitalize(),
            round(random.uniform(5, 50), 2),
            random.choice([True, False])
        ])
