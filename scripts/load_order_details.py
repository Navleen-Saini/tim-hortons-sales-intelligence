import pandas as pd
import psycopg2
from dotenv import load_dotenv
import os 

df = pd.read_csv("data/raw/order_details.csv")

load_dotenv()


connection = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    port=os.getenv("DB_PORT")
)

cursor = connection.cursor()

try:

    for index, row in df.iterrows():
        cursor.execute(
            """
            INSERT INTO order_details
            (order_detail_id, order_id, product_id, quantity, unit_price)
            VALUES (%s, %s, %s, %s, %s)
            ON CONFLICT (order_detail_id) DO NOTHING
            """,
            (
                int(row["order_detail_id"]),
                int(row["order_id"]),
                int(row["product_id"]),
                int(row["quantity"]),
                float(row["unit_price"])
            )
        )

    connection.commit()
    print("\nLoaded Successfully")

except Exception as e:
    
    connection.rollback()
    print("Error", e)

finally:

    cursor.close()
    connection.close()
