def run_program(program: str) -> int:
    waypoints: str = "roygbv"
    num_waypoints: int = len(waypoints)

    char_distance: dict[tuple[str, str], int] = {}
    for i1, c1 in enumerate(waypoints):
        for i2, c2 in enumerate(waypoints):
            # distance from c1 -> c2
            distance = (i2 - i1) % num_waypoints
            char_distance[(c1, c2)] = distance if distance else num_waypoints

    print(char_distance)

    curr = waypoints[0]
    travelled: int = 0
    for c in program:
        travelled += char_distance[(curr, c)]
        curr = c

    return travelled


# 3485
def part1() -> None:
    with open("data/day2/input.txt") as f:
        program = f.read().strip()
    print(run_program(program))


# 6013
def part2() -> None:
    from collections import Counter
    with open("data/day2/input.txt") as f:
        program_moves = Counter(f.read().strip())

    program = ""
    preferred_order: str = "rvbgyo"
    for move in preferred_order:
        if move in program_moves:
            program += (move * program_moves[move])

    print(run_program(program))


if __name__ == "__main__":
    part1()
    part2()
