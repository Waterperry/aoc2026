def part1() -> None:
    print(int(sorted(set(open("data/day1/input.txt").read().splitlines()), key=lambda n: open("data/day1/input.txt").read().splitlines().count(n), reverse=True)[0]) * int(sorted(set(open("data/day1/input.txt").read().splitlines()), key=lambda n: open("data/day1/input.txt").read().splitlines().count(n), reverse=True)[1]) * int(sorted(set(open("data/day1/input.txt").read().splitlines()), key=lambda n: open("data/day1/input.txt").read().splitlines().count(n), reverse=True)[2]))


def part2() -> None:
    print(int(sorted(set(open("data/day1/input.txt").read().splitlines()), key=lambda n: open("data/day1/input.txt").read().splitlines().count(n), reverse=True)[-3]) * int(sorted(set(open("data/day1/input.txt").read().splitlines()), key=lambda n: open("data/day1/input.txt").read().splitlines().count(n), reverse=True)[-1]) * int(sorted(set(open("data/day1/input.txt").read().splitlines()), key=lambda n: open("data/day1/input.txt").read().splitlines().count(n), reverse=True)[-2]))


if __name__ == "__main__":
    part1()
    part2()
