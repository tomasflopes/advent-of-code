from collections import deque

with open(0, "r") as f:
    data = [
        (int(line.split("-")[0]), list(map(int, line.split("-")[1].split(","))))
        for line in f.readlines()
    ]

g = {}
for x, neighbors in data:
    g.setdefault(x, set())
    for y in neighbors:
        g[x].add(y)
        g.setdefault(y, set()).add(x)


def find_distances(graph, start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in distances:
                distances[neighbor] = distances[node] + 1
                queue.append(neighbor)

    return distances


def find_center(graph):
    best_node = None
    best_radius = None

    for start in graph:
        distances = find_distances(graph, start)
        radius = max(distances.values())
        if best_radius is None or radius < best_radius:
            best_node = start
            best_radius = radius

    return best_node


def find_coordinates(graph, anchors, target):
    distances = {light: find_distances(graph, light) for light in anchors}
    first_anchor = next(iter(anchors))
    anchor_x, anchor_y = anchors[first_anchor]
    candidates = {}

    for light in graph:
        radius = distances[first_anchor][light]
        positions = set()
        for x in range(anchor_x - radius, anchor_x + radius + 1):
            remaining = radius - abs(x - anchor_x)
            for y in {anchor_y - remaining, anchor_y + remaining}:
                if all(
                    abs(x - anchors[anchor][0]) + abs(y - anchors[anchor][1])
                    == distances[anchor][light]
                    for anchor in anchors
                ):
                    positions.add((x, y))
        candidates[light] = positions

    changed = True
    while changed:
        changed = False
        for light, neighbors in graph.items():
            for neighbor in neighbors:
                valid = {
                    position
                    for position in candidates[light]
                    if any(
                        abs(position[0] - other[0]) + abs(position[1] - other[1]) == 1
                        for other in candidates[neighbor]
                    )
                }
                if valid != candidates[light]:
                    candidates[light] = valid
                    changed = True

    return next(iter(candidates[target]))


print("Part 1: ", find_center(g))
p = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
print("Part 2: ", find_coordinates(g, p, 2026))
