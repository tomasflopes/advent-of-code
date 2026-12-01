N_ROUNDS = 20
N_MONKEYS = 8

monkeys = [{} for _ in range(N_MONKEYS)]
n_inspected_items = [0 for _ in range(N_MONKEYS)]


def apply_operation(item, op, value):
    if value == 'old':
        return int(item) ** 2
    if op == '+':
        return int(item) + int(value)
    elif op == '*':
        return int(item) * int(value)
    elif op == '-':  # just in case
        return int(item) - int(value)


with open("input.txt") as f:
    i = 0
    for group in zip(*[f]*5):
        monkeys[i]['id'] = i
        monkeys[i]['items'] = [int(item)
                               for item in group[0].strip().split()]
        monkeys[i]['operation'], monkeys[i]['value'] = group[1].strip().split()
        monkeys[i]['condition'] = int(group[2].strip())
        monkeys[i]['if_true'] = int(group[3].strip())
        monkeys[i]['if_false'] = int(group[4].strip())
        i += 1


for i in range(N_ROUNDS):
    for monkey in monkeys:
        current_items = monkey['items']
        for i in range(len(current_items)):
            monkey['items'].append(apply_operation(
                current_items[i], monkey['operation'], monkey['value']))
            if current_items[i] % monkey['condition'] == 0:
                monkeys[monkey['if_true']]['items'].append(current_items[i])
            else:
                monkeys[monkey['if_false']]['items'].append(current_items[i])
            monkey['items'].remove(current_items[i])
            n_inspected_items[monkey['id']] += 1

# sort n_inspected_items by value
n_inspected_items = sorted(n_inspected_items, reverse=True)
print()
print(n_inspected_items)
print(n_inspected_items[0] * n_inspected_items[1])

# 16592 -> Low
