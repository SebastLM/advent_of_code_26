from copy import copy

# [[(i1,j1),(i2,j2),(i3,j3),(i4,j4)],[...],...]
squares = []
num_squares = 0

def update_squares(i, j):
    completed_sqs = 0
    for s in copy(squares):
        in_square = False
        match len(s):
            case 1:
                if i == s[0][0]:
                    in_square = True
            case 2:
                if j == s[0][1] and i - s[0][0] == s[1][1] - s[0][1]:
                    in_square = True
            case 3:
                if i == s[2][0] and j == s[1][1]:
                    in_square = True
                    completed_sqs += 1

        if in_square:
            squares.append(copy(s)) # keep copy of existing square
            s.append((i, j))

    squares.append([(i, j)])
    return completed_sqs

with open("day3.input", 'r') as f:
    i = 0
    for line in f.readlines():
        j = 0
        for c in line:
            if c == '#':
                num_squares += update_squares(i, j)
            j += 1
        i += 1

print(num_squares)