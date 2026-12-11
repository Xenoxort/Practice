import pandas as pd

df = pd.DataFrame({
    "hour": ["09:00", "10:00", "11:00", "12:00"],
    "demand_kw": [10, 14, 12, 12],
    "solar_kw": [7, 4, 8, 3],
    "battery_limit_kw": [3, 5, 2, 10],
})

# Task1 - Battery Request
df["battery_request_kw"] = df.apply(lambda row : max(0, row["demand_kw"] - row["solar_kw"]), axis=1)
print(df)

# Task2 - Battery Limit Check
battery = zip(df["hour"], df["battery_limit_kw"], df["battery_request_kw"])
hour_insuff = [hour for (hour, limit, request) in battery if request > limit]
print(hour_insuff)

# Task 3 - Zip for Battery Request
req = zip(df["demand_kw"], df["solar_kw"])
br_kw = [max(0, demand-solar) for demand, solar in req]
print(br_kw)


