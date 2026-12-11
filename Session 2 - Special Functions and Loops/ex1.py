raw_readings = [" 1200 ", "", "950", "NA", " 1500", "800 "]

# Task1 - Clean White Spaces
cleaned = list(map(str.strip, raw_readings))
print(cleaned)

# Task2 - Filter Digits
only_digits = list(filter(str.isdigit, cleaned))
print(only_digits)

# Task3 - Turn to Numbers
kilowatts = list(map(lambda item: int(item) / 1000, only_digits))
print(kilowatts)

# Task4 - List Comprehension
kw_list = [int(item) / 1000 for item in cleaned if item.isdigit()]
print(kw_list)
