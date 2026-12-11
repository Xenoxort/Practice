hours = ["09:00", "10:00", "11:00", "12:00"]
forecast = [12.0, 15.0, 13.0, 16.0]
actual = [11.0, 17.0, 13.5, 14.0]

# Task1 - Difference Dictionary
comb = zip(hours, forecast, actual)
differences = {
    hour : actual_val - forecast_val
    for hour, forecast_val, actual_val in comb}
print(differences)


# Task2 - Sort the hours
sorted_hours = sorted(hours, key = lambda hour : abs(differences[hour]), reverse=True)
print(sorted_hours)

# Task3 - Mean absolute error
mae = sum(abs(diff) for diff in differences.values()) / len(differences)
print(mae)


