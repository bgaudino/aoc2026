import re
from collections import deque
from itertools import product

from helpers import get_input

buttons = re.sub(r"\[|\]", "", get_input()).split(" ")


def press(button: str, time: int):
    if button == "bksp":
        return int(str(time)[:-1] or 0)
    if button == "oct":
        return int(oct(time)[2:])
    if button.startswith("*"):
        return time * int(button[1:])
    if button.startswith("/"):
        return 0 if time == 0 else time // int(button[1:])
    if "->" in button:
        before, after = button.split("->")
        return int(str(time).replace(before, after))
    return int(button) if time == 0 else int(f"{time}{button}")


def cook_time(buttons: list[str]):
    time = 0
    for button in buttons:
        time = press(button, time)
    return time


part1 = sum({cook_time(p) for p in product(buttons, repeat=3)})
print(part1)

times = set()
queue = deque([(b, 0) for b in buttons])
while queue:
    button, time = queue.popleft()
    time = press(button, time)
    if time in times or time > 9999:
        continue
    times.add(time)
    for button in buttons:
        queue.append((button, time))

part2 = sum(times)
print(part2)
