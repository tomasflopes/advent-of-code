with open(0, "r") as f:
    data = [int(line.strip()) for line in f.read().splitlines()]


print("Part 1:", sum(1 for x, y in zip(data, data[1:]) if x < y))
sums = [x + y + z for x, y, z in zip(data, data[1:], data[2:])]
print("Part 2:", sum(1 for x, y in zip(sums, sums[1:]) if x < y))
