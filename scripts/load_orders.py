import pandas as pd
import os
import psycopg2
from dotenv import load_dotenv

df = pd.read_csv("data/raw/orders.csv")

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
        INSERT INTO orders
        (order_id, store_id, order_date, payment_method, order_time, order_status)
        VALUES (%s, %s, %s, %s, %s, %s)
        ON CONFLICT(order_id) DO NOTHING
        """,
       (
           int(row["order_id"]),
           int(row["store_id"]),
           row["order_date"],
           row["payment_method"],
           row["order_time"],
           row["order_status"]
       ) 
          
    )

try:

    connection.commit()
    print("\nLoaded Successfully")

except Exception as e:
    connection.rollback()
    print("Error:", e)

finally:
    cursor.close()
    connection.close()