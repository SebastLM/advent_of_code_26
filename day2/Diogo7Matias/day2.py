from collections import defaultdict

waypoints = "roygbv"

with open("day2.input", 'r') as f:
    instructions = f.readline()

# -------------------------------------------------------------------------

def modular_sum(num1: int, num2: int, mod: int) -> int:
    return (num1 + num2) % mod

# updates distance and pos
def apply_instruction(pos: int, instr: str, dist: int) -> tuple[int, int]:
    if waypoints[pos] == instr:
        pos = modular_sum(pos, 1, len(waypoints))
        dist += 1

    while waypoints[pos] != instr:
        pos = modular_sum(pos, 1, len(waypoints))
        dist += 1

    return (pos, dist)

def part_1() -> str:
    distance, pos = 0, 0
    for i in instructions:
        pos, distance = apply_instruction(pos, i, distance)
    return str(distance)

def part_2() -> str:
    distance, pos = 0, 0
    instructions_left = defaultdict(int)
    for i in instructions:
        instructions_left[i] += 1

    done = False
    while True:
        offset = 0
        instruction = waypoints[pos]
        # choose current optimal instruction 
        while not instructions_left[instruction]:
            offset += 1
            instruction = waypoints[modular_sum(pos, -offset, len(waypoints))]
            if offset >= len(waypoints): # no instructions left
                done = True
                break
        if done:
            break

        pos, distance = apply_instruction(pos, instruction, distance)
        instructions_left[instruction] -= 1
    
    return str(distance)

# -------------------------------------------------------------------------

# print(part_1())
print(part_2())