from helpers import get_input

seed, start, length = [length.split(" ")[-1] for length in get_input().split("\n")]
start, length = int(start), int(length)

password = seed
for n in range(start + length - len(seed)):
    password += password[n - 1 : n - 1 + n][::-1]

part1 = password[start - 1 : start + length - 1]
print(part1)
