from helpers import get_input

barcodes = get_input().split("\n")


def find_pattern(code):
    for i in range(1, len(code)):
        segment = list(code[:i])
        for j, color in enumerate(code):
            if color == "?":
                continue
            k = j % i
            if segment[k] == "?":
                segment[k] = color
            elif segment[k] != color:
                break
        else:
            return "".join(segment)
    return code


part1 = sum(len(find_pattern(c)) for c in barcodes)
print(part1)
code = "".join(barcodes)
part2 = len(find_pattern(code))
print(part2)
