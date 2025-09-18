import csv
import random

# Food items with their correct country/region of origin
menu_region = {
    "Pizza": "Italy",
    "Burger": "USA",
    "Pasta": "Italy",
    "Sandwich": "UK",
    "Salad": "Mediterranean",
    "Sushi": "Japan",
    "Tacos": "Mexico",
    "Fries": "Belgium",
    "Steak": "Argentina",
    "Soup": "France",
    "Ice Cream": "Italy",
    "Cake": "France",
    "Coffee": "Ethiopia",
    "Tea": "China",
    "Smoothie": "USA",
    "Dumplings": "China",
    "Curry": "India",
    "Paella": "Spain",
    "Biryani": "India",
    "Hotdog": "Germany",
    "Falafel": "Middle East",
    "Gnocchi": "Italy",
    "Chowder": "USA",
    "Pancakes": "USA",
    "Waffles": "Belgium",
    "Crepe": "France",
    "Ramen": "Japan",
    "Samosa": "India",
    "Spring Roll": "China",
    "Goulash": "Hungary",
    "Kimchi": "Korea",
    "Pho": "Vietnam",
    "Pad Thai": "Thailand",
    "Baklava": "Turkey",
    "Bruschetta": "Italy",
    "Lasagna": "Italy",
    "Quesadilla": "Mexico",
    "Enchilada": "Mexico",
    "Moussaka": "Greece",
    "Tiramisu": "Italy",
    
}

# Create CSV
with open("menu_items_200_correct.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["id", "item", "price", "is_active", "region"])
    
    for i, (item, region) in enumerate(menu_region.items(), start=1):
        writer.writerow([
            i,
            item,
            round(random.uniform(50, 500), 2),  # price
            True,    # is_active
            region                               # correct country of origin
        ])
