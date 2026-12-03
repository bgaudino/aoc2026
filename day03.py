from helpers import get_input

data = get_input().split("\n")

trees = set()
max_x, max_y = len(data[0]) * 2, len(data) * 2

for y, row in enumerate(data):
    for x, point in enumerate(row):
        if point == '#':
            trees.add((x, y))


def is_square(x, y, size, rotation=0):
    tl = x, y
    tr = x + size - rotation, y + rotation
    bl = x - rotation, y + size - rotation
    br = x + size - (rotation * 2), y + size
    return all(p in trees for p in (tl, tr, bl, br))

part1 = 0
part2 = 0
for y in range(0, max_y):
    for x in range(0, max_x):
        for s in range(1, max_x - x):
            if (x, y) not in trees:
                continue
            if is_square(x, y, s):
                part1 += 1
            for r in range(0, s):
                if is_square(x, y, s, r):
                    part2 += 1

print(part1)
print(part2)