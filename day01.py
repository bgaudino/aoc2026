from collections import Counter
from math import prod

from helpers import get_input

ids = [int(id) for id in get_input().split("\n")]
counter = Counter(ids)
most_common = counter.most_common()
part1 = prod(id for id, _ in most_common[:3])
part2 = prod(id for id, _ in most_common[-3:])
print(part1)
print(part2)
