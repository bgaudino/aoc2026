from helpers import get_input

PATTERN = "roygbv"

program = list(get_input())
position = 0
part1 = 0


def get_distance(curr_pos, next_pos):
    if next_pos == curr_pos:
        return len(PATTERN)
    elif next_pos > curr_pos:
        return next_pos - curr_pos
    return len(PATTERN) - curr_pos + next_pos


for waypoint in program:
    next_position = PATTERN.index(waypoint)
    part1 += get_distance(position, next_position)
    position = next_position

print(part1)

position = 0
part2 = 0


def get_furthest(pos):
    from_pos = PATTERN[pos:] + PATTERN[:pos]
    return from_pos[0] + "".join(reversed(from_pos[1:]))


while program:
    furthest = get_furthest(position)
    for waypoint in furthest:
        if waypoint not in program:
            continue
        next_position = PATTERN.index(waypoint)
        part2 += get_distance(position, next_position)
        position = next_position
        program.remove(waypoint)
        break

print(part2)
