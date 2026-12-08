from collections import defaultdict

from helpers import get_input


lights = defaultdict(set)

for line in get_input().split("\n"):
    light, rest = line.split("-")
    neighbors = rest.split(",")
    lights[light] |= set(neighbors)
    for neighbor in neighbors:
        lights[neighbor].add(light)


def remove_edges(lights):
    interior = {
        light: neighbors for light, neighbors in lights.items() if len(neighbors) == 4
    }
    for light, neighbors in interior.items():
        interior[light] = {n for n in neighbors if n in interior}
    return interior


interior = remove_edges(lights)

while len(interior) > 1:
    interior = remove_edges(interior)

part1 = interior.popitem()[0]
print(part1)
