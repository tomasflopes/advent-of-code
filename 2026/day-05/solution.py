from collections import deque
from itertools import product

import re

OP_REGEX = re.compile(
    r"\[(?:(?P<literal>\d+)|\*(?P<multiply>\d+)|/(?P<divide>\d+)"
    r"|(?P<from>\d+)->(?P<to>\d+)|(?P<octal>oct)|(?P<backspace>bksp))\]"
)


def parse_op(op):
    match = OP_REGEX.fullmatch(op)
    if match is None:
        raise ValueError(f"Invalid operation: {op!r}")

    groups = match.groupdict()
    for kind in ("literal", "multiply", "divide"):
        if groups[kind] is not None:
            return kind, (groups[kind],)

    for kind in ("octal", "backspace"):
        if groups[kind] is not None:
            return kind, ()

    return "replace", (groups["from"], groups["to"])


def apply_op(x, op, digit_cap=None):
    kind, args = parse_op(op)

    if kind == "literal":
        result = int(f"{x}{args[0]}")
    elif kind == "multiply":
        result = x * int(args[0])
    elif kind == "divide":
        result = x // int(args[0])
    elif kind == "octal":
        result = int(format(x, "o"))
    elif kind == "backspace":
        result = int(str(x)[:-1] or "0")
    elif kind == "replace":
        result = int(str(x).replace(args[0], args[1]) or "0")

    if digit_cap is not None and result >= 10**digit_cap:
        return x

    return result


with open(0, "r") as f:
    data = [op.strip() for op in f.readline().split()]

seen = {0}
for press_count in range(1, 4):
    for operations in product(data, repeat=press_count):
        x = 0
        for op in operations:
            x = apply_op(x, op)
        seen.add(x)

p1 = sum(seen)

seen = {0}
pending = deque([0])
while pending:
    x = pending.popleft()
    for op in data:
        next_x = apply_op(x, op, digit_cap=4)
        if next_x not in seen:
            seen.add(next_x)
            pending.append(next_x)

p2 = sum(seen)

print("Part 1: ", p1)
print("Part 2: ", p2)
