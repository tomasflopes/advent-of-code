grid = [[0] * 500 for _ in range(500)]

def print_grid(g):
    for row in g:
        print(''.join(['#' if x == 1 else '.' for x in row]))
    print()

def flood_fill(g, x, y):
    if x < 0 or x >= len(g[0]) or y < 0 or y >= len(g):
        return
    if g[y][x] != 0:
        return

    g[y][x] = 1

    flood_fill(g, x + 1, y)
    flood_fill(g, x - 1, y)
    flood_fill(g, x, y + 1)
    flood_fill(g, x, y - 1)

with open(0, 'r') as f:
    lines = [x.split()[:2] for x in f.read().splitlines()]

print(lines)

pos = (0, 0)
for direction, distance in lines:
    distance = int(distance)

    dx, dy = 0, 0
    if direction == 'R':
        dx = 1
    elif direction == 'L':
        dx = -1
    elif direction == 'U':
        dy = -1
    elif direction == 'D':
        dy = 1

    for _ in range(distance):
        nx, ny = pos[0] + dx, pos[1] + dy


        grid[ny][nx] = 1

        pos = (nx, ny)

flood_fill_start_pos = (1, 1)

flood_fill(grid, 1, 1)
count = sum(row.count(1) for row in grid)

print_grid(grid)
print(count)
