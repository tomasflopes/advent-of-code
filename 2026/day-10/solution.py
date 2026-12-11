from collections import deque
from functools import lru_cache
from heapq import heappop, heappush
from itertools import count
from math import prod


def minimum_instructions(rows):
    height, width = len(rows), len(rows[0])
    walkable = {}
    robots = []
    shelters = []

    for row in range(height):
        for column in range(width):
            tile = rows[row][column]
            if tile != "#":
                walkable[(row, column)] = len(walkable)
                if tile == "@":
                    robots.append((row, column))
                elif tile == "S":
                    shelters.append((row, column))

    coordinates = [None] * len(walkable)
    for coordinate, node in walkable.items():
        coordinates[node] = coordinate

    neighbors = [[] for _ in coordinates]
    for node, (row, column) in enumerate(coordinates):
        for adjacent in (
            (row - 1, column),
            (row + 1, column),
            (row, column - 1),
            (row, column + 1),
        ):
            if adjacent in walkable:
                neighbors[node].append(walkable[adjacent])

    unvisited = set(range(len(coordinates)))
    components = []
    while unvisited:
        component = {unvisited.pop()}
        queue = deque(component)
        while queue:
            current = queue.popleft()
            for adjacent in neighbors[current]:
                if adjacent in unvisited:
                    unvisited.remove(adjacent)
                    component.add(adjacent)
                    queue.append(adjacent)
        components.append(component)

    if len(components) > 1:
        total = 0
        for component in components:
            component_coordinates = {coordinates[node] for node in component}
            component_rows = [
                "".join(
                    tile if (row, column) in component_coordinates else "#"
                    for column, tile in enumerate(line)
                )
                for row, line in enumerate(rows)
            ]
            total += minimum_instructions(component_rows)
        return total

    robot_positions = tuple(sorted(walkable[position] for position in robots))
    shelter_positions = tuple(walkable[position] for position in shelters)
    robot_count = len(robot_positions)
    infinity = 10**9

    distance_to_shelters = []
    for shelter in shelter_positions:
        distances = [infinity] * len(coordinates)
        distances[shelter] = 0
        queue = deque([shelter])
        while queue:
            current = queue.popleft()
            for adjacent in neighbors[current]:
                if distances[adjacent] == infinity:
                    distances[adjacent] = distances[current] + 1
                    queue.append(adjacent)
        distance_to_shelters.append(distances)

    if robot_count == 1 and len(shelter_positions) == 1:
        return distance_to_shelters[0][robot_positions[0]]

    def mac(costs):
        size = len(costs)
        row_potential = [0] * (size + 1)
        column_potential = [0] * (size + 1)
        matching = [0] * (size + 1)
        previous_column = [0] * (size + 1)

        for row in range(1, size + 1):
            matching[0] = row
            current_column = 0
            minimum_reduced_cost = [infinity] * (size + 1)
            used = [False] * (size + 1)
            while True:
                used[current_column] = True
                current_row = matching[current_column]
                delta = infinity
                next_column = 0
                for column in range(1, size + 1):
                    if used[column]:
                        continue
                    reduced_cost = (
                        costs[current_row - 1][column - 1]
                        - row_potential[current_row]
                        - column_potential[column]
                    )
                    if reduced_cost < minimum_reduced_cost[column]:
                        minimum_reduced_cost[column] = reduced_cost
                        previous_column[column] = current_column
                    if minimum_reduced_cost[column] < delta:
                        delta = minimum_reduced_cost[column]
                        next_column = column
                if delta >= infinity:
                    return infinity
                for column in range(size + 1):
                    if used[column]:
                        row_potential[matching[column]] += delta
                        column_potential[column] -= delta
                    else:
                        minimum_reduced_cost[column] -= delta
                current_column = next_column
                if matching[current_column] == 0:
                    break

            while current_column:
                prior_column = previous_column[current_column]
                matching[current_column] = matching[prior_column]
                current_column = prior_column

        return -column_potential[0]

    @lru_cache(maxsize=None)
    def heuristic(positions):
        costs = [
            [distance_to_shelters[shelter][position] for shelter in range(robot_count)]
            for position in positions
        ]
        estimate = mac(costs)
        return estimate

    goal = set(shelter_positions)
    tie_breaker = count()
    frontier = [(heuristic(robot_positions), 0, next(tie_breaker), robot_positions)]
    best_steps = {robot_positions: 0}

    while frontier:
        _, steps, _, positions = heappop(frontier)
        if steps != best_steps[positions]:
            continue
        if all(position in goal for position in positions):
            return steps

        occupied = set(positions)
        for index, position in enumerate(positions):
            for adjacent in neighbors[position]:
                if adjacent in occupied:
                    continue
                next_positions = tuple(
                    sorted(positions[:index] + positions[index + 1 :] + (adjacent,))
                )
                next_steps = steps + 1
                if next_steps >= best_steps.get(next_positions, infinity):
                    continue
                best_steps[next_positions] = next_steps
                estimate = heuristic(next_positions)
                heappush(
                    frontier,
                    (
                        next_steps + estimate,
                        next_steps,
                        next(tie_breaker),
                        next_positions,
                    ),
                )


def minimum_broadcast_instructions(rows):
    height, width = len(rows), len(rows[0])
    walkable = {}
    robots = []
    shelters = []

    for row in range(height):
        for column in range(width):
            tile = rows[row][column]
            if tile != "#":
                walkable[(row, column)] = len(walkable)
                if tile == "@":
                    robots.append((row, column))
                elif tile == "S":
                    shelters.append((row, column))

    coordinates = [None] * len(walkable)
    for coordinate, node in walkable.items():
        coordinates[node] = coordinate

    neighbors = [[] for _ in coordinates]
    for node, (row, column) in enumerate(coordinates):
        for adjacent in (
            (row - 1, column),
            (row + 1, column),
            (row, column - 1),
            (row, column + 1),
        ):
            if adjacent in walkable:
                neighbors[node].append(walkable[adjacent])

    robot_positions = tuple(sorted(walkable[position] for position in robots))
    shelter_positions = tuple(walkable[position] for position in shelters)
    goal = set(shelter_positions)
    infinity = 10**9

    distance_to_shelters = []
    for shelter in shelter_positions:
        distances = [infinity] * len(coordinates)
        distances[shelter] = 0
        queue = deque([shelter])
        while queue:
            current = queue.popleft()
            for adjacent in neighbors[current]:
                if distances[adjacent] == infinity:
                    distances[adjacent] = distances[current] + 1
                    queue.append(adjacent)
        distance_to_shelters.append(distances)

    def heuristic(positions):
        return max(
            min(
                distance_to_shelters[shelter][position]
                for shelter in range(len(shelters))
            )
            for position in positions
        )

    directions = (
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1),
    )
    tie_breaker = count()
    frontier = [(heuristic(robot_positions), 0, next(tie_breaker), robot_positions)]
    best_steps = {robot_positions: 0}

    while frontier:
        _, steps, _, positions = heappop(frontier)
        if steps != best_steps[positions]:
            continue
        if all(position in goal for position in positions):
            return steps

        occupied = set(positions)
        for row_delta, column_delta in directions:
            next_positions = []
            for position in positions:
                row, column = coordinates[position]
                destination = walkable.get((row + row_delta, column + column_delta))
                if destination is None or destination in occupied:
                    destination = position
                next_positions.append(destination)

            next_positions = tuple(sorted(next_positions))
            next_steps = steps + 1
            if next_steps >= best_steps.get(next_positions, infinity):
                continue
            best_steps[next_positions] = next_steps
            heappush(
                frontier,
                (
                    next_steps + heuristic(next_positions),
                    next_steps,
                    next(tie_breaker),
                    next_positions,
                ),
            )


with open(0, "r") as f:
    regions = []
    for block in f.read().strip().split("\n\n"):
        rows = block.splitlines()
        regions.append(rows)

minimums = [minimum_instructions(region) for region in regions]
print("Part 1:", prod(minimums))
minimums = [minimum_broadcast_instructions(region) for region in regions]
print("Part 2:", prod(minimums))
