hotels = [
    ("Canal", {"wifi", "gym", "breakfast"}),
    ("Park", {"wifi", "pool", "breakfast"}),
    ("Central", {"wifi", "gym", "spa"}),
    ("Airport", {"wifi", "shuttle"}),
]

'''shared_am = []
for i in range(len(hotels)):
    for j in range(i+1, len(hotels)):
        name1 = hotels[i][0]
        name2 = hotels[j][0]
        am1 = hotels[i][1]
        am2 = hotels[j][1]
        shared = am1 & am2
        if len(shared) >= 2:
            shared_am.append((name1, name2, sorted(shared)))'''

shared_am = [
    (name1, name2, sorted(am1 & am2))
    for i, (name1, am1) in enumerate(hotels)
    for (name2, am2) in hotels[i+1:]
    if len(am1 & am2) >= 2
]

print(shared_am)


