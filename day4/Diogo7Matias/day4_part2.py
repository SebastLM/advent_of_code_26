from functools import reduce

res = 0
with open("day4.input") as f:
    barcode = reduce(lambda result, current: result + current.strip(), f.readlines(), "")
    n = len(barcode)

    for k in range(1, n + 1):
        instructions = {}
        valid = True
        for i, c in enumerate(barcode):
            if c == '?':
                continue

            pos = i % k
            if pos in instructions and instructions[pos] != c:
                valid = False
                break

            instructions[pos] = c

        if valid:
            res = k
            break

print(res)