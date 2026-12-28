import pandas as pd

# Generating all dates
calendar = pd.DataFrame({
    "date": pd.date_range("2026-01-01", "2026-12-31", freq="D")
})

#Getting day names
calendar["day_name"] = calendar["date"].dt.day_name()

# Separaitng weekends
calendar["is_weekend"] = calendar["day_name"].isin(
    ["Saturday", "Sunday"]
)

# Identify public holidays
public_holidays = [
    "2026-01-01",
    "2026-02-16",
    "2026-04-03",
    "2026-05-18",
    "2026-07-01",
    "2026-09-07",
    "2026-09-30",
    "2026-10-12",
    "2026-12-25"
]

calendar["is_public_holiday"] = (
    calendar["date"].isin(pd.to_datetime(public_holidays))
)

# Identify approximate school holidays
school_holidays = [
    ("2026-01-01", "2026-01-02"),
    ("2026-03-30", "2026-04-03"),
    ("2026-07-01", "2026-09-08"),
    ("2026-12-21", "2026-12-31")
]

calendar["is_school_holiday"] = False

for start, end in school_holidays:
    calendar.loc[
        calendar["date"].between(start, end),
        "is_school_holiday"
    ] = True

print(calendar.head(10))
print("\nTotal dates:", len(calendar))

# Check selected dates
test_dates = [
    "2026-01-01",
    "2026-02-16",
    "2026-07-15",
    "2026-10-15"
]

print("\nCalendar validation:")

print(
    calendar[
        calendar["date"].isin(pd.to_datetime(test_dates))
    ].to_string(index=False)
)

# Set base demand multiplier by day of week
calendar["demand_multiplier"] = 1.0

calendar.loc[
    calendar["day_name"] == "Friday",
    "demand_multiplier"
] = 1.6

calendar.loc[
    calendar["day_name"] == "Saturday",
    "demand_multiplier"
] = 1.6

calendar.loc[
    calendar["day_name"] == "Sunday",
    "demand_multiplier"
] = 0.5

# Reduce demand on public holidays
calendar.loc[
    calendar["is_public_holiday"],
    "demand_multiplier"
] *= 0.4

# Reduce demand during school holidays
calendar.loc[
    calendar["is_school_holiday"],
    "demand_multiplier"
] *= 0.7

print("\nDemand multiplier by day:")
print(
    calendar[
        ["date", "day_name", "is_public_holiday",
         "is_school_holiday", "demand_multiplier"]
    ].head(15)
)

# Saving CSV
calendar.to_csv("data/raw/calendar.csv")