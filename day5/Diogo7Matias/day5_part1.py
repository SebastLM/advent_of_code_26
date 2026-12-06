from functools import reduce

class ButtonType(str):
    def __eq__(self, pattern):
        return pattern in self is not None

def push(button, state):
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
            print(state)
            print("button: " + button)
            for i, c in enumerate(state):
                if c == button[0]:
                    state = state[:i] + button[-1] + state[i+1:]
            print(state)
        case "/":
            state = str(int(state) // int(button[1:]))
        case "*":
            state = str(int(state) * int(button[1:]))
        case _:
            if state != "0":
                state += button
            else:
                state = button
    return state

with open("day5.input", 'r') as f:
    nums = set()
    buttons = f.readline().split(' ')
    states = ["0"]
    for b1 in buttons:
        s = push(b1, states[-1])
        states.append(s)
        nums.add(s)
        for b2 in buttons:
            s = push(b2, states[-1])
            states.append(s)
            nums.add(s)
            for b3 in buttons:
                s = push(b3, states[-1])
                nums.add(s)
            states.pop()
        states.pop()

print(reduce(lambda res, curr: res + int(curr), nums, 0))
