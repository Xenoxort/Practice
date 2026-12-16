from pathlib import Path
from collections import Counter

#print(Path.cwd())
labels_path = Path("data") / "labels.txt"
print(labels_path.resolve())

# Task 2 - Write Function
def read_labels(path):
    with open(path) as file:
        for line in file:
            cleaned = line.strip().lower()
            if cleaned:
                yield cleaned

# Task 3 - Call and use Counter
gen1 = read_labels(labels_path)
first = next(gen1, None)
count1 = Counter(gen1)
#print(count1)

# Task 4 - Sort
gen2 = read_labels(labels_path)
count2 = Counter(gen2)
print(count2)
sorted_dict = dict(sorted(count2.items(), key = lambda item : (-item[1], item[0])))
print(sorted_dict)
