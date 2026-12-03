from helpers import get_input

data = get_input().split("\n")

trees = set()

for y, row in enumerate(data):
    for x, point in enumerate(row):
        if point == "#":
            trees.add((x, y))


part1 = 0
part2 = 0

for x, y in trees:
    for nx, ny in trees:
        size, rotation = nx - x, ny - y

        if size <= 0 or rotation < 0:
            continue

        if (x - rotation, y + size) in trees and (nx - rotation, ny + size) in trees:
            part2 += 1
            if rotation == 0:
                part1 += 1

print(part1)
print(part2)
