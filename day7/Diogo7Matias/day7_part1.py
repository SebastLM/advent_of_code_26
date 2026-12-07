locations = {}
with open("day7.input", 'r') as f:
    for line in f.readlines():
        tokens = line.strip().split(' ')
        match len(tokens):
            case 4: # A is at x,y
                locations[tokens[0]] = tuple(map(int, tokens[3].split(',')))
            case 5: # A is +x,+y from B
                locations[tokens[0]] = tuple([tokens[4]] + list(map(int, tokens[2].replace("+", "").split(','))))
            case 6: # A is between B and C
                locations[tokens[0]] = ("between", tokens[3], tokens[5])

# for k in locations.keys():
#     print(f"{k}: {locations[k]}")

def visit(node):
    # print(node)
    instruction = locations[node]
    if len(instruction) == 2:
        # print(f"visited location {node}: {locations[node]}")
        return instruction
    elif len(instruction) == 3:
        if instruction[0] == "between":
            # print(f"visiting between {instruction[1]} and {instruction[2]}")
            left = visit(instruction[1])
            right = visit(instruction[2])
            locations[node] = tuple((x + y) // 2 for x, y in zip(left, right))
        else:
            base_coords = visit(instruction[0])
            locations[node] = tuple(x + y for x,y in zip(base_coords, instruction[1:]))
    # print(f"visited location {node}: {locations[node]}")
    return locations[node]

res = visit("SHOVEL")
print(res)