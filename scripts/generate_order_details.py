import pandas as pd
import random

random.seed(42)

products = pd.read_csv("data/raw/products.csv")
orders = pd.read_csv("data/raw/orders.csv")

product_ids = products["product_id"].tolist()

# Creating a dictionary to look up product prices using product IDs
product_prices = dict(zip(
    products["product_id"],
    products["price"]
))

order_details = []

order_detail_id = 1

for order_id in orders["order_id"]:

    number_of_products = random.randint(1,3)

    selected_products = random.sample(
        product_ids, number_of_products
    )

    for product_id in selected_products:

        quantity = random.randint(1,3)
        unit_price = product_prices[product_id]

        order_details.append({
            "order_detail_id": order_detail_id,
            "order_id": order_id,
            "product_id": product_id,
            "quantity": quantity,
            "unit_price": unit_price
        })

        order_detail_id +=1

details_df = pd.DataFrame(order_details)

print(details_df.head(10))
print("\nTotal order details:", len(details_df))
print("Missing values:", details_df.isnull().sum().sum())
print("Duplicate detail IDs:", details_df["order_detail_id"].duplicated().sum())

# Saving CSV
details_df.to_csv("data/raw/order_details.csv", index=False)

# Check for invalid order IDs
invalid_orders = ~details_df["order_id"].isin(orders["order_id"])

print("Invalid order IDs:", invalid_orders.sum())

# Check for invalid product IDs
invalid_products = ~details_df["product_id"].isin(products["product_id"])

print("Invalid product IDs:", invalid_products.sum())

# Check for duplicate products within the same order
duplicate_products = details_df.duplicated(
    subset=["order_id", "product_id"]
)

print("Duplicate products in same order:", duplicate_products.sum())