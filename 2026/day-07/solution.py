import re

instructions = []

with open(0, "r") as f:
    for line in f:
        line = line.strip()
        if match := re.fullmatch(r"([A-Z]+) is at (-?\d+),(-?\d+)", line):
            instructions.append(
                ("at", match.group(1), int(match.group(2)), int(match.group(3)))
            )
        elif match := re.fullmatch(
            r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)", line
        ):
            instructions.append(
                (
                    "from",
                    match.group(1),
                    int(match.group(2)),
                    int(match.group(3)),
                    match.group(4),
                )
            )
        elif match := re.fullmatch(
            r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line
        ):
            instructions.append(
                ("between", match.group(1), match.group(2), match.group(3))
            )

locations = {}
remaining = instructions
targets = {"SHOVEL", "X"} & {instruction[1] for instruction in instructions}
while not targets.issubset(locations):
    resolved = 0
    for instruction in remaining:
        kind, *args = instruction
        candidates = []
        if kind == "at":
            name, x, y = args
            candidates.append((name, (x, y)))
        elif kind == "from":
            name, dx, dy, origin = args
            if origin in locations:
                candidates.append(
                    (
                        name,
                        (locations[origin][0] + dx, locations[origin][1] + dy),
                    )
                )
            if name in locations:
                candidates.append(
                    (
                        origin,
                        (locations[name][0] - dx, locations[name][1] - dy),
                    )
                )
        else:
            name, first, second = args
            if first in locations and second in locations:
                candidates.append(
                    (
                        name,
                        tuple(
                            (locations[first][i] + locations[second][i]) / 2
                            for i in range(2)
                        ),
                    )
                )
            if name in locations and first in locations:
                candidates.append(
                    (
                        second,
                        tuple(
                            2 * locations[name][i] - locations[first][i]
                            for i in range(2)
                        ),
                    )
                )
            if name in locations and second in locations:
                candidates.append(
                    (
                        first,
                        tuple(
                            2 * locations[name][i] - locations[second][i]
                            for i in range(2)
                        ),
                    )
                )

        for name, position in candidates:
            if name not in locations:
                locations[name] = position
                resolved += 1

    if not resolved:
        break


def solve_location(target):
    graph = {}
    for instruction in instructions:
        names = instruction[1:2]
        if instruction[0] == "from":
            names += (instruction[4],)
        elif instruction[0] == "between":
            names += instruction[2:4]
        for name in names:
            graph.setdefault(name, set()).update(set(names) - {name})
            graph[name]

    component = set()
    pending = [target]
    while pending:
        name = pending.pop()
        if name not in component:
            component.add(name)
            pending.extend(graph.get(name, set()) - component)

    names = sorted(component)
    indexes = {name: index for index, name in enumerate(names)}
    rows = []

    def add_equation(terms, rhs):
        coefficients = {}
        for name, coefficient in terms:
            index = indexes[name]
            coefficients[index] = coefficients.get(index, 0) + coefficient
        coefficients = {
            index: coefficient
            for index, coefficient in coefficients.items()
            if coefficient
        }
        rows.append((coefficients, tuple(value for value in rhs)))

    for instruction in instructions:
        kind, *args = instruction
        if kind == "at":
            name, x, y = args
            if name in component:
                add_equation(((name, 1),), (x, y))
        elif kind == "from":
            name, dx, dy, origin = args
            if name in component:
                add_equation(((name, 1), (origin, -1)), (dx, dy))
        else:
            name, first, second = args
            if name in component:
                add_equation(
                    ((name, 2), (first, -1), (second, -1)), (0, 0)
                )

    for name, position in locations.items():
        if name in component:
            add_equation(((name, 1),), position)

    pivots = {}
    for coefficients, rhs in rows:
        while coefficients:
            column = min(coefficients)
            if column not in pivots:
                scale = coefficients[column]
                coefficients = {
                    index: value / scale
                    for index, value in coefficients.items()
                }
                rhs = tuple(value / scale for value in rhs)
                pivots[column] = (coefficients, rhs)
                break

            pivot, pivot_rhs = pivots[column]
            factor = coefficients[column]
            for index, value in pivot.items():
                coefficients[index] = (
                    coefficients.get(index, 0) - factor * value
                )
            coefficients = {
                index: value
                for index, value in coefficients.items()
                if value
            }
            rhs = tuple(
                rhs[axis] - factor * pivot_rhs[axis] for axis in range(2)
            )

    free = set(range(len(names))) - set(pivots)
    expressions = {index: {index: 1} for index in free}
    values = {index: (0, 0) for index in free}
    for column in sorted(pivots, reverse=True):
        coefficients, rhs = pivots[column]
        expression = {}
        position = list(rhs)
        for index, coefficient in coefficients.items():
            if index == column:
                continue
            for free_index, free_coefficient in expressions[index].items():
                expression[free_index] = (
                    expression.get(free_index, 0)
                    - coefficient * free_coefficient
                )
            position = [
                position[axis] - coefficient * values[index][axis]
                for axis in range(2)
            ]
        expressions[column] = {
            index: coefficient
            for index, coefficient in expression.items()
            if coefficient
        }
        values[column] = tuple(position)

    target_index = indexes[target]
    if expressions[target_index]:
        raise ValueError(f"Could not uniquely resolve {target}")
    return values[target_index]


for target in targets - locations.keys():
    locations[target] = solve_location(target)

print(f"Part 1: {locations['SHOVEL'][0]},{locations['SHOVEL'][1]}")
print(f"Part 2: {int(locations['X'][0])},{int(locations['X'][1])}")
