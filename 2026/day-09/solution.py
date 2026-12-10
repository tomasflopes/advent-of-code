from collections import deque

with open(0, "r") as f:
    grid = [line.strip() for line in f if line.strip()]

shapes = {
    "|": frozenset(("N", "S")),
    "-": frozenset(("E", "W")),
    "F": frozenset(("S", "E")),
    "7": frozenset(("S", "W")),
    "L": frozenset(("N", "E")),
    "J": frozenset(("N", "W")),
}
shape_glyph = {directions: glyph for glyph, directions in shapes.items()}
directions = (
    (-1, 0, "N", "S"),
    (0, 1, "E", "W"),
    (1, 0, "S", "N"),
    (0, -1, "W", "E"),
)
height, width = len(grid), len(grid[0])
trace_count = sum(tile != "#" for row in grid for tile in row)

domains = [
    [
        {frozenset()} if tile == "#" else
        set(shapes.values()) if tile == "." else
        {shapes[tile]}
        for tile in row
    ]
    for row in grid
]

for r in range(height):
    for c in range(width):
        if grid[r][c] != "#":
            domains[r][c] = {
                shape for shape in domains[r][c]
                if all(
                    connector not in shape
                    or 0 <= r + dr < height and 0 <= c + dc < width
                    for dr, dc, connector, _ in directions
                )
            }

def propagate(queue, trail=None):
    while queue:
        r, c, nr, nc, connector, opposite = queue.popleft()
        supported = {
            shape for shape in domains[r][c]
            if any(
                (connector in shape) == (opposite in neighbor_shape)
                for neighbor_shape in domains[nr][nc]
            )
        }
        if supported == domains[r][c]:
            continue
        if not supported:
            return False
        if trail is not None:
            trail.append((r, c, domains[r][c]))
        domains[r][c] = supported
        for dr, dc, neighbor_connector, current_connector in directions:
            ar, ac = r + dr, c + dc
            if (0 <= ar < height and 0 <= ac < width
                    and (ar, ac) != (nr, nc)):
                queue.append(
                    (ar, ac, r, c, current_connector, neighbor_connector)
                )
    return True


queue = deque()
for r in range(height):
    for c in range(width):
        for dr, dc, connector, opposite in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < height and 0 <= nc < width:
                queue.append((r, c, nr, nc, connector, opposite))

if not propagate(queue):
    raise ValueError("Inconsistent trace connections")

print_time = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
part1 = 0
for r in range(height):
    for c in range(width):
        tile = grid[r][c]
        if tile == ".":
            if len(domains[r][c]) != 1:
                continue
            tile = shape_glyph[next(iter(domains[r][c]))]
        if tile != "#":
            part1 += print_time[tile] * (1 + r + 1000 * c)


def has_partial_cycle():
    parent = list(range(height * width))
    size = [1] * (height * width)

    def find(node):
        while parent[node] != node:
            parent[node] = parent[parent[node]]
            node = parent[node]
        return node

    for r in range(height):
        for c in range(width):
            if grid[r][c] == "#":
                continue
            for dr, dc, connector, opposite in directions[1:3]:
                nr, nc = r + dr, c + dc
                if nr >= height or nc >= width or grid[nr][nc] == "#":
                    continue
                if not all(connector in shape for shape in domains[r][c]):
                    continue
                if not all(opposite in shape for shape in domains[nr][nc]):
                    continue
                left, right = find(r * width + c), find(nr * width + nc)
                if left == right:
                    if size[left] < trace_count:
                        return True
                else:
                    if size[left] < size[right]:
                        left, right = right, left
                    parent[right] = left
                    size[left] += size[right]
    return False


def search(trail):
    if has_partial_cycle():
        return False

    choice = None
    choice_key = None
    for r in range(height):
        for c in range(width):
            if len(domains[r][c]) <= 1:
                continue
            fixed_neighbors = sum(
                len(domains[r + dr][c + dc]) == 1
                for dr, dc, _, _ in directions
                if 0 <= r + dr < height and 0 <= c + dc < width
            )
            key = (len(domains[r][c]), -fixed_neighbors)
            if choice_key is None or key < choice_key:
                choice, choice_key = (r, c), key
    if choice is None:
        return True

    r, c = choice
    for shape in sorted(domains[r][c], key=lambda value: shape_glyph[value]):
        mark = len(trail)
        trail.append((r, c, domains[r][c]))
        domains[r][c] = {shape}
        queue = deque()
        for dr, dc, connector, opposite in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < height and 0 <= nc < width:
                queue.append((nr, nc, r, c, opposite, connector))
                queue.append((r, c, nr, nc, connector, opposite))
        if propagate(queue, trail) and search(trail):
            return True
        while len(trail) > mark:
            tr, tc, old_domain = trail.pop()
            domains[tr][tc] = old_domain
    return False


if not search([]):
    raise ValueError("No single-loop repair exists")

part2 = sum(
    print_time[shape_glyph[next(iter(domains[r][c]))]] * (1 + r + 1000 * c)
    for r in range(height)
    for c in range(width)
    if grid[r][c] != "#"
)

print("Part 1:", part1)
print("Part 2:", part2)
