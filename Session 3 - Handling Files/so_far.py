from pathlib import Path
from collections import Counter

# Task 1 - Define path and print it
labels_path = Path("data") / "labels.txt"
print(labels_path.resolve())

# Task 2 - Clean file
def clean_txt(path_file):
    with open(path_file) as file:
        for line in file:
            cleaned = line.strip().lower()
            if cleaned:
                yield cleaned

# Task 3 - Inspect the first value
cleaned_file = clean_txt(labels_path)
first = next(cleaned_file, None)
print(first)

count = Counter(cleaned_file)
print(count)

# Task 4 - Sort
gen2 = clean_txt(labels_path)
count2 = Counter(gen2)
sorted_list = sorted(count2.items(), key = lambda item : (-item[1], item[0]))
sorted_dict = dict(sorted_list)
print(sorted_dict)


output_path = Path("output") / "label_counts.txt"
with open(output_path, "w") as output_file:
    for key, val in sorted_dict.items():
        output_file.write(f"{key}: {val}\n")

# ---------- Ex2 ----------
import csv
from pathlib import Path

readings_path = Path("data") / "readings.csv"

# Task 1 - Tuples
def read_readings(path):
    with open(path, newline="") as csv_file:
        for row in csv.DictReader(csv_file):
            time = row["time"]
            demand_kw = float(row["demand_kw"])
            solar_kw = float(row["solar_kw"])

            yield (time, demand_kw, solar_kw)

gen1 = read_readings(readings_path)

# Task 2 - Next
print(next(gen1, None))
print(any(tup for tup in gen1 if tup[1] > 10))
print(next(gen1, None))

# Task 3 - Add new line
from shutil import copyfile
updated_path = Path("output") / "readings_updated.csv"

copyfile(readings_path, updated_path)

with open(updated_path, "a", newline="") as up_file:
    writer = csv.writer(up_file)
    writer.writerow(["13:00", 9, 4])
