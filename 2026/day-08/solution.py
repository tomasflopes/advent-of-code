from math import sqrt

with open(0, "r") as f:
    l = f.readlines()
    seed = l[0].split()[1].strip()
    start = int(l[1].split(":")[1].strip())
    length = int(l[2].split(":")[1].strip())


res = seed
step = 1

while len(res) <= length + start:
    sub = res[step - 1 :][:step]
    res += sub[::-1]
    step += 1


print("Part 1:", res[start - 1 : start + length - 1])


def char_at(index, seed):
    while index >= len(seed):
        relative_index = index - len(seed)
        step = (int(sqrt(8 * relative_index + 1)) + 1) // 2
        previous_length = len(seed) + step * (step - 1) // 2
        index = 2 * step - 2 - (index - previous_length)
    return seed[index]


OFFSET = 100000000000000
res = ""
for i in range(length):
    res += char_at(start + OFFSET + i - 1, seed)

print("Part 2:", res)
