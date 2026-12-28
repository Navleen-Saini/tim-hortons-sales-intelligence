import pandas as pd
import os
import psycopg2
from dotenv import load_dotenv

# Reading CSV file
df = pd.read_csv("data/raw/products.csv")

# Connecting to PostgreSQL
load_dotenv()

connection = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    port=os.getenv("DB_PORT")
)

cursor = connection.cursor()

for index, row in df.iterrows():

    cursor.execute(
        """
        INSERT INTO products
        (product_id, product_name, category, price)
        VALUES (%s, %s, %s, %s)
        ON CONFLICT (product_id) DO NOTHING
        """,
    (
        int(row["product_id"]),
        row["product_name"],
        row["category"],
        float(row["price"])
    )
)

connection.commit()

cursor.close()
connection.close()

print("Products Loaded successfully")