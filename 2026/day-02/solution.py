data = input().strip()

order = "roygbv"
positions = {color: i for i, color in enumerate(order)}


def clockwise_distance(start, end):
    distance = (positions[end] - positions[start]) % len(order)
    return distance or len(order)


current = "r"
part1 = 0

for color in data:
    part1 += clockwise_distance(current, color)
    current = color

remaining = list(data)
current = "r"
part2 = 0

while remaining:
    next_color = max(
        remaining,
        key=lambda color: clockwise_distance(current, color),
    )
    part2 += clockwise_distance(current, next_color)
    current = next_color
    remaining.remove(next_color)

print(f"Part 1: {part1}")
print(f"Part 2: {part2}")
