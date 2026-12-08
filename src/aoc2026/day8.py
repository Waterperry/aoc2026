def part1() -> None:
    with open("data/day8/input.txt") as f:
        seed, start, length = f.read().splitlines()

    start, length = int(start), int(length)
    target_length = start + length
    passwd = seed
    n = 0
    while len(passwd) < target_length:
        # run an iteration
        passwd += passwd[n:n+n+1][::-1]
        n += 1

    print(passwd[start-1:start-1+length])


def part2() -> None:
    with open("data/day8/example") as f:
        seed, start, length = f.read().splitlines()

    start, length = int(start), int(length)
    start += 100_000_000_000_000
    target_length = start + length
    passwd = seed
    n = 0
    while n + len(passwd) < target_length:
        # run an iteration
        passwd += passwd[0:n+1][::-1]
        n += 1
        passwd = passwd[1:]  # remove dead start of string
        if n % 1_000 == 0:
            print(f"{n:>020_}, {len(passwd)}")

    print(passwd[start-1:start-1+length])

if __name__ == "__main__":
    part1()
    part2()
