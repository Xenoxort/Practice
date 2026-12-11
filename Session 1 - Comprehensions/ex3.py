
readings = [12, None, 18, 21, None, 25]
it_r = iter(readings)
first = next(it_r)
second = next(it_r)
print(first)
print(second)
res = sum(v for v in it_r if v is not None)
print(res)
fin = next(it_r, "finished")
print(fin)
print(next(iter(readings), "finished"))


