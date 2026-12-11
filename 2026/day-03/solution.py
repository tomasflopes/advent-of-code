with open(0, "r") as f:
    data = [line.strip() for line in f.readlines()]

p1, p2 = 0, 0

for row in range(len(data)):
    for column in range(len(data[0])):
        if data[row][column] != "#":
            continue

        for size in range(1, min(len(data) - row, len(data[0]) - column)):
            if (
                data[row][column + size] == "#"
                and data[row + size][column] == "#"
                and data[row + size][column + size] == "#"
            ):
                p1 += 1

trees = {
    (row, column)
    for row, line in enumerate(data)
    for column, cell in enumerate(line)
    if cell == "#"
}

rotated_squares = 0
for row, column in trees:
    for next_row, next_column in trees:
        row_delta = next_row - row
        column_delta = next_column - column
        if row_delta == 0 and column_delta == 0:
            continue

        other_corner = (row - column_delta, column + row_delta)
        fourth_corner = (next_row - column_delta, next_column + row_delta)

        if other_corner in trees and fourth_corner in trees:
            rotated_squares += 1

p2 = rotated_squares // 4

print("Part 1: ", p1)
print("Part 2: ", p2)
