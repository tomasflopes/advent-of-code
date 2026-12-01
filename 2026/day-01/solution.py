from collections import Counter
from math import prod

with open(0, "r") as f:
    data = [int(line.strip()) for line in f.readlines()]

c = Counter(data)
s = c.most_common()

p1 = prod(x[0] for x in s[:3])
p2 = prod(x[0] for x in s[-3:])

print("Part 1: ", p1)
print("Part 2: ", p2)
