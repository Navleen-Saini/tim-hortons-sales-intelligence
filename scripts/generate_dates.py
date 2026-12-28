import pandas as pd

#Generating dates for one year
dates = pd.date_range(
    start="2026-01-01",
    end="2026-12-31",
    freq="D"
)

# Creating DataFrame
df = pd.DataFrame({
    "date_id": dates
})

# Getting date info
df["day_name"] = df["date_id"].dt.day_name()
df["month"] = df["date_id"].dt.month
df["quarter"] = df["date_id"].dt.quarter
df["year"] = df["date_id"].dt.year

# Save CSV
df.to_csv("data/raw/dates.csv", index=False)

print("Total dates:", len(df))
print(df.head())
print("\nDates CSV created successfully!")