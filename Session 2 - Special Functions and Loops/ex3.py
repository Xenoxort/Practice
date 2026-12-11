machines = [("A", 4), ("B", 7), ("C", 10)]  # (name, kW)
windows = [("morning", 2), ("night", 4)]    # (name, hours)

'''
energy_use = []
for m in machines:
    for w in windows:
        eu = m[1] * w[1]
        if eu <= 20:
            energy_use.append((m[0], w[0], eu))'''


energy_use = [(m[0], w[0], m[1]*w[1]) for m in machines for w in windows if m[1]*w[1] <= 20]
print(energy_use)


