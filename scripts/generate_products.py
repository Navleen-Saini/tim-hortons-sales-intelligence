import pandas as pd
from pathlib import Path

# 1. Create product data
data = [
    (1, "Original Blend", "Hot Beverages", 2.00),
    (2, "Dark Roast", "Hot Beverages", 2.00),
    (3, "Steeped Tea", "Hot Beverages", 2.50),
    (4, "Iced Capp", "Cold Beverages", 4.25),
    (5, "Hot Chocolate", "Beverages", 3.25),
    (6, "Original Donut", "Donuts", 1.50),
    (7, "Chocolate Dip Donut", "Donuts", 1.75),
    (8, "Boston Cream Donut", "Donuts", 1.85),
    (9, "Honey Cruller", "Donuts", 1.75),
    (10, "Apple Fritter", "Donuts", 2.00),
    (11, "French Vanilla", "Hot Beverages", 3.00),
    (12, "Hot Chocolate (Specialty)", "Hot Beverages", 3.00),
    (13, "White Hot Chocolate", "Hot Beverages", 3.00),
    (14, "Cappuccino", "Hot Beverages", 5.00),
    (15, "Latte", "Hot Beverages", 5.00),
    (16, "Iced Coffee", "Cold Beverages", 4.00),
    (17, "Cold Brew", "Cold Beverages", 4.00),
    (18, "Farmer Sausage Wrap", "Breakfast Wrap", 6.50),
    (19, "Farmer Egg Wrap", "Breakfast Wrap", 6.50),
    (20, "Farmer Bacon Wrap", "Breakfast Wrap", 6.50),
    (21, "Farmer Sausage and Bacon Wrap", "Breakfast Wrap", 8.50),
    (22, "Bacon Breakfast Sandwich", "Breakfast Sandwich", 5.50),
    (23, "Sausage Breakfast Sandwich", "Breakfast Sandwich", 5.50),
    (24, "Egg Breakfast Sandwich", "Breakfast Sandwich", 5.50),
    (25, "Chicken Wrap", "Lunch Wrap", 7.50),
    (26, "Chicken Bacon Wrap", "Lunch Wrap", 8.50),
    (27, "Cilantro Chicken Wrap", "Lunch Wrap", 9.50),
    (28, "Habanero Chicken Wrap", "Lunch Wrap", 9.50),
    (29, "Turkey Sandwich", "Lunch Sandwich", 7.00),
    (30, "Crispy Chicken Sandwich", "Lunch Sandwich", 6.00),
    (31, "Supreme Stack", "Lunch Sandwich", 8.00),
    (32, "Potato Wedges", "Sides", 2.75),
    (33, "Hashbrown", "Sides", 2.00),
    (34, "Plain Bagel", "Bagels", 2.00),
    (35, "Everything Bagel", "Bagels", 2.25),
    (36, "Sesame Bagel", "Bagels", 2.25),
    (37, "12 Grain Bagel", "Bagels", 2.50),
    (38, "Blueberry Muffin", "Muffins", 2.50),
    (39, "Chocolate Chip Muffin", "Muffins", 2.50),
    (40, "Fruit Explosion Muffin", "Muffins", 2.75),
    (41, "Raisin Bran Muffin", "Muffins", 2.50),
    (42, "Chocolate Glazed Timbits", "Timbits", 0.40),
    (43, "Honey Dip Timbits", "Timbits", 0.40),
    (44, "Birthday Cake Timbits", "Timbits", 0.40),
    (45, "Sour Cream Glazed Timbits", "Timbits", 0.40),
    (46, "Old Fashioned Plain Timbits", "Timbits", 0.40)
]

# Converting data into Pandas DataFrame
columns = ["product_id", "product_name", "category", "price"]

df = pd.DataFrame(data, columns=columns)

# Data Checking
print("Total products:", len(df))

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate product IDs:", df["product_id"].duplicated().sum())
print("\nDuplicate product Names:", df["product_name"].duplicated().sum())

# Trying some exercises
#1.
print("\nCategory Hot Beverages has these number of products:", df["category"].eq("Hot Beverages").sum())
#2.
totalsum = df["price"].sum();
totalproducts = len(df);
print("\nAverage product price:", totalsum/totalproducts)
print("\nAverage product price:", df["price"].mean())
#3.
most_expensive = df.loc[df["price"].idxmax()]
print("\nMost expensive product:", most_expensive)

#4.
cheapest_product = df.loc[df["price"].idxmin()]
print("\nCheapest product:", cheapest_product)

#5.
print("\nAverage price by category:", df.groupby("category")["price"].mean())

#6.
top_5 = df.sort_values(by="price", ascending=False).head(5)
print("\n5 most expensive products", top_5)

# Saving DataFrame in CSV format and file
output_path = Path("data/raw/products.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output_path, index=False)

print("\nProducts CSV created successfully")
