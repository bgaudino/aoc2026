from helpers import get_input

known = {}
unknown = {}
for line in get_input().split("\n"):
    location, _, instructions = line.partition(" is ")
    if instructions.startswith("at"):
        coordinates = [int(c) for c in instructions.split("at ")[1].split(",")]
        known[location] = coordinates
    else:
        unknown[location] = instructions

while "SHOVEL" in unknown:
    for location, instructions in unknown.items():
        if " from " in instructions:
            coordinates, _, landmark = instructions.partition(" from ")
            if landmark in known:
                x, y = known[landmark]
                dx, dy = [int(c) for c in coordinates.split(",")]
                known[location] = (x + dx, y + dy)
        elif "between" in instructions:
            _, a, _, b = instructions.split(" ")
            if a in known and b in known:
                ax, ay = known[a]
                bx, by = known[b]
                cx = (ax + bx) // 2
                cy = (ay + by) // 2
                known[location] = (cx, cy)
    unknown = {k: v for k, v in unknown.items() if k not in known}

x, y = known["SHOVEL"]
print(f"{x},{y}")
