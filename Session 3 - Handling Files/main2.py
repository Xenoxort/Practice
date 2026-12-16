from pathlib import Path
from shutil import copyfile
import csv
import pandas as pd

readings_path = Path("data") / "readings.csv"

# Task 1 - Write Function
def read_readings(path):
    with open(path, newline="") as file:
        for row in csv.DictReader(file):
            time = row["time"]
            demand_kw = float(row["demand_kw"])
            solar_kw = float(row["solar_kw"])

            yield (time, demand_kw, solar_kw)

# Task 2 - Next and Any
gen1 = read_readings(readings_path)
print(next(gen1, None))

demand10 = any(demand_kw > 10 for _, demand_kw, _ in gen1)
print(demand10)
print(next(gen1, None))

# Task 3 - Update CSV file
updated_path = Path("output") / "readings_updated.csv"
updated_path.parent.mkdir(exist_ok=True)

copyfile(readings_path, updated_path)

with open(updated_path, "a", newline="") as file:
    adder = csv.writer(file)
    adder.writerow(["13:00", "9", "4"])

# Task 4 - Load CSV into pandas
df = pd.read_csv(updated_path)

df["battery_request_kw"] = df.apply(lambda row : max(0, row["demand_kw"] - row["solar_kw"]), axis = 1)

battery_path = Path("output") / "battery_requests.csv"
df.to_csv(battery_path, index = False)


