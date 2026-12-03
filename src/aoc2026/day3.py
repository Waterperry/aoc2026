from typing import NamedTuple
from itertools import product


class Point(NamedTuple):
    x: int
    y: int


def part1() -> None:  # 374
    with open("data/day3/input.txt") as f:
        grid: list[list[str]] = [list(l) for l in f.read().splitlines()]

    positions: set[Point] = {
        Point(x, y)
        for x in range(len(grid))
        for y in range(len(grid[0]))
        if grid[x][y] == "#"
    }

    num_squares: int = 0
    for (x1, y1), (x2, y2) in product(positions, positions):
        if x1 >= x2 or y1 >= y2:
            continue
        if abs(x1 - x2) != abs(y1 - y2):
            continue  # no rectangles
        if (x1, y2) in positions and (x2, y1) in positions:
            num_squares += 1

    print(num_squares)


def part2() -> None:  # 1920
    with open("data/day3/input.txt") as f:
        grid: list[list[str]] = [list(l) for l in f.read().splitlines()]

    positions: set[Point] = {
        Point(x, y)
        for x in range(len(grid))
        for y in range(len(grid[0]))
        if grid[x][y] == "#"
    }

    squares: set[tuple[Point, ...]] = set()
    for (x1, y1), (x2, y2) in product(positions, positions):
        if x2 <= x1 and y2 <= y1 or x2 < x1:
            continue

        # vectors
        ab = Point(x2 - x1, y2 - y1)
        ad = Point(ab[1], -ab[0])

        # vertices
        A = Point(x1, y1)
        B = Point(x2, y2)
        C = Point(A[0] + ab[0] + ad[0], A[1] + ab[1] + ad[1])
        D = Point(A[0] + ad[0], A[1] + ad[1])

        if C in positions and D in positions:
            squares.add(tuple(sorted((A, B, C, D))))  # sort to avoid permutations

    print(len(squares))


if __name__ == "__main__":
    part1()
    part2()
