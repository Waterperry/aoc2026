from collections.abc import Callable
from itertools import product


def dec2oct(i: int) -> int:
    if i < 8:
        return i
    max_power = 0
    while 8**(max_power+1) <= i:
        max_power += 1

    quots = []
    for _pow in range(max_power, -1, -1):
        div = 8**_pow
        quots.append(i // div)
        i %= div

    return int("".join(str(q) for q in quots))


def parse_command(s: str) -> Callable[[int], int]:
    if s == "[oct]":
        return dec2oct
    elif s == "[bksp]":
        return lambda n: int(str(n)[:-1] or "0")
    elif "*" in s:
        return lambda n: n * int("".join(c for c in s if c.isnumeric()))
    elif "/" in s:
        return lambda n: n // int("".join(c for c in s if c.isnumeric()))
    elif "->" in s:
        src, dst = s.replace("[", "").replace("]", "").split("->")
        return lambda n: int(str(n).replace(src, dst))
    else:
        nums = "".join(c for c in s if c.isnumeric())
        return lambda n: int(str(n) + nums)


# 16122
def part1() -> None:
    with open("data/day5/input.txt") as f:
        command_strings = f.read().strip().split(" ")
    commands = [parse_command(c) for c in command_strings]
    nums = set()
    for f1 in commands:
        nums.add(f1(0))
    for f1, f2 in product(commands, commands):
        nums.add(f1(f2(0)))
    for f1, f2, f3 in product(commands, commands, commands):
        nums.add(f1(f2(f3(0))))
    print(sum(nums))


def part2() -> None:
    with open("data/day5/input.txt") as f:
        command_strings = f.read().strip().split(" ")
    commands = [parse_command(c) for c in command_strings]

    reached: set[int] = {0}

    found_new = True
    while found_new:
        found_new = False
        for cmd in commands:
            for num in reached.copy():
                maybe_new = cmd(num)
                if maybe_new < 10_000 and maybe_new not in reached:
                    reached.add(maybe_new)
                    found_new = True

    print(reached)
    print(len(reached))
    print(sum(reached))

if __name__ == "__main__":
    part1()
    part2()
