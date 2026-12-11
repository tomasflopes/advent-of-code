with open(0, "r") as f:
    data = [line.strip() for line in f.readlines()]


def is_part(period, line):
    colors_by_slot = [set() for _ in range(period)]

    for i, color in enumerate(line):
        if color == "?":
            continue

        slot = colors_by_slot[i % period]
        slot.add(color)

        if len(slot) > 1:
            return False

    return True


p1 = sum(next(i for i in range(1, len(line) + 1) if is_part(i, line)) for line in data)

data = "".join(data)
p2 = next(i for i in range(1, len(data) + 1) if is_part(i, data))

print("Part 1: ", p1)
print("Part 2: ", p2)
