from collections import Counter
import heapq

with open("day1.input") as f:
    freq = Counter(map(int, f))

most_frequent = heapq.nsmallest(3, freq.items(), key=lambda x: x[1])

print(most_frequent)
print(most_frequent[0][0] * most_frequent[1][0] * most_frequent[2][0])