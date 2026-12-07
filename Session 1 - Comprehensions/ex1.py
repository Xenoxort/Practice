from collections import Counter

text = "Solar wind solar grid Wind solar storage grid"
w_list = text.lower().split()
cnt = Counter(w_list)
count_list = [(word, count) for word, count in cnt.items() if count > 1]
count_list.sort(key = lambda pair: (-pair[1], pair[0]))


print(w_list)
print(cnt)
print(count_list)


