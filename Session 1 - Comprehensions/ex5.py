power = {"09:00": 10, "09:15": 13, "09:30": 13, "09:45": 9}

def power_changes(power: dict):
    gen = ((time, pow) for time, pow in power.items())
    _, curr_pow = next(gen, (None, None))
    for time, pow in gen:
        change = pow - curr_pow
        if change != 0:
            yield time, change
        curr_pow = pow

fun_gen = power_changes(power)
print(list(fun_gen))

ranked = sorted(power_changes(power), key = lambda item: abs(item[1]), reverse=True)
print(ranked)

# sort original power dict using power readings
timestamps = power.keys()
sorted_times = sorted(timestamps, key = power.get)
print(sorted_times)
