from functools import reduce
from collections import deque

MAX_LEN = 4

class ButtonType(str):
    def __eq__(self, pattern):
        return pattern in self is not None

def push(button, state):
    state_copy = state
    button = button[1:-1]
    match ButtonType(button): # deve haver uma maneira mais simples de fazer isto
        case "bksp":
            if len(state) > 1:
                state = state[:-1]
            else:
                state = "0"
        case "oct":
            state = oct(int(state))[2:]
        case "->":
            for i, c in enumerate(state):
                if c == button[0]:
                    state = state[:i] + button[-1] + state[i+1:]
        case "/":
            state = str(int(state) // int(button[1:]))
        case "*":
            state = str(int(state) * int(button[1:]))
        case _:
            if state != "0":
                state += button
            else:
                state = button
    return state if len(state) <= MAX_LEN else state_copy
                
with open("day5.input", 'r') as f:
    buttons = f.readline().split(' ')

    # (state, action)
    nodes = [("0", b) for b in buttons]

    visited = set()
    queue = deque(nodes)
    nums = set()

    # bfs
    while queue:
        state, button = queue.popleft()
        new_state = push(button, state)
        nums.add(new_state)
        
        for b in buttons:
            if (new_state, b) not in visited:
                visited.add((new_state, b))
                queue.append((new_state, b))

print(reduce(lambda res, curr: res + int(curr), nums, 0))
