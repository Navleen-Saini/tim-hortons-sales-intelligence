import pandas as pd
import random

# Loading demand Calendar
calendar = pd.read_csv("data/raw/calendar.csv")

# Making results repeatable
random.seed(42)

# Generating 50,000 unique order IDs
order_ids = range(1, 50001)

print("Total orders:", len(order_ids))

# Generating order dates using Demand Calendar

# Converting date to datetime
calendar["date"] = pd.to_datetime(calendar["date"])

# Geting dates and weights
available_dates = calendar["date"].tolist()
date_weights = calendar["demand_multiplier"].tolist()

order_dates = random.choices(
    available_dates,
    weights=date_weights,
    k=50000
)

order_dates = pd.to_datetime(order_dates)

print("\nSample weighted order dates:")
print(order_dates[:10])

# Generating random order times
order_times = []

hours = list(range(24))

weights = [
    4, #24
    3, #1
    1, #2
    1, #3
    3, #4
    4, #5
    8, #6
    10, #7
    12, #8
    14, #9
    16, #10
    18, #11
    18, #12
    12, #13
    8, #14
    8, #15
    10, #16
    10, #17
    9, #18
    8, #19
    7, #20
    6, #21
    4, #22
    4, #23
]


for i in range(50000):

    hour = random.choices(hours, weights=weights)[0]

    minute = random.randint(0,59)
    second = random.randint(0,59)

    order_times.append(
        f"{hour:02d}:{minute:02d}:{second:02d}"
    )

print("\nSample order times:")
print(order_times[:5])

# Creating DataFrame for Orders
orders = pd.DataFrame({
    "order_id": order_ids,
    "store_id": 1,
    "order_date": order_dates,
    "order_time": order_times
})

print("\nOrders DataFrame:")
print(orders.head())

print("\nDataset information:")
orders.info()

print("\nTotal rows:", len(orders))

# Generating payment methods

payment_methods = random.choices(
    ["Debit", "Credit", "Cash", "Gift Card"],
    weights=[50, 60, 10, 8],
    k=50000
)

orders["payment_method"] = payment_methods

print("\nPayment method distribution:")
print(orders["payment_method"].value_counts())

# Generating random order statuses 

order_statuses = random.choices(
    ["Completed", "Cancelled", "Refunded"],
    weights=[96,3,1],
    k=50000
)

orders["order_status"] = order_statuses

print("\nOrder status distribution:")
print(orders["order_status"].value_counts())

print("\nOrder status percentages:")
print(
    orders["order_status"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

print("\nFinal DataFrame:")
print(orders.head())

print("\nDataset information:")
orders.info()

print("\nTotal orders:", len(orders))
print("Missing values:", orders.isnull().sum().sum())
print("Duplicate order IDs:", orders["order_id"].duplicated().sum())

# Saving CSV

orders.to_csv("data/raw/orders.csv", index=False)

# Analyse orders by weekday
orders["day_name"] = orders["order_date"].dt.day_name()

weekday_orders = (
    orders.groupby("day_name")
    .size()
    .reset_index(name="total_orders")
)

weekday_orders["percentage"] = (
    weekday_orders["total_orders"] / len(orders) * 100
).round(2)

print("\nOrders by weekday:")
print(weekday_orders)

# Merge order data with calendar information
orders_analysis = orders.merge(
    calendar,
    left_on="order_date",
    right_on="date",
    how="left"
)

# Comparing average orders per date
holiday_analysis = orders_analysis.groupby(
    ["is_public_holiday", "is_school_holiday"]
).agg(
    total_orders=("order_id", "count"),
    total_days=("order_date", "nunique")
).reset_index()

holiday_analysis["average_orders_per_day"] = (
    holiday_analysis["total_orders"] /
    holiday_analysis["total_days"]
).round(2)

print("\nHoliday demand analysis:")
print(holiday_analysis.to_string(index=False))