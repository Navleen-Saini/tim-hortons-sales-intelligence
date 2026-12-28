import pandas as pd
import psycopg2
from dotenv import load_dotenv
import os 

# Reading CSV
df = pd.read_csv("data/raw/dates.csv")

# Connect to PostgreSQL
load_dotenv()

connection = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    port=os.getenv("DB_PORT")
)

cursor = connection.cursor()

# Insert dates
for index, row in df.iterrows():

    cursor.execute(
        """
        INSERT INTO dates
        (date_id, day_name, month, quarter, year)
        VALUES (%s, %s, %s, %s, %s)
        ON CONFLICT (date_id) DO NOTHING
        """,
        (
            row["date_id"],
            row["day_name"],
            int(row["month"]),
            int(row["quarter"]),
            int(row["year"])
        )
    )

connection.commit()

cursor.close()
connection.close()

print("Dates loaded successfully!")