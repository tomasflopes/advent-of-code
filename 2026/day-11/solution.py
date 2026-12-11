import re

with open(0, "r") as f:
    data = [line.strip() for line in f.readlines()]

pattern = re.compile(
    r"^acc\s*=\s*(?P<left>acc|-?\d+)\s*(?P<op>[+-])\s*"
    r"(?P<right>acc|-?\d+)"
    r"(?:\s+if\s+acc\s*(?P<condition>>|<|)\s*"
    r"(?P<limit>-?\d+))?$"
)


def resolve(value):
    return acc if value == "acc" else int(value)


def parse_values(left, right, limit, acc):
    return (
        resolve(left),
        resolve(right),
        int(limit) if limit is not None else None,
    )


def apply_op(l, op, r):
    return l + r if op == "+" else l - r


instructions = []
for line_number, line in enumerate(data, start=1):
    match = pattern.fullmatch(line)
    instructions.append(match.groupdict())

acc = 2026
for instruction in instructions:
    left, op, right, condition, limit = instruction.values()
    left, right, limit = parse_values(left, right, limit, acc)
    should_apply = (
        condition is None
        or (condition == ">" and acc > limit)
        or (condition == "<" and acc < limit)
    )

    if should_apply:
        acc = apply_op(left, op, right)

p2 = 0
print(f"Part 1: ", acc)
print(f"Part 2: ", p2)
