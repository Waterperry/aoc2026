def part1() -> None:  # 374
    print((lambda grid: (lambda positions: sum(1 for (x1, y1), (x2, y2) in [(t1, t2) for t1 in positions for t2 in positions] if ( not (x1 >= x2 or y1 >= y2) and not abs(x1 - x2) != abs(y1 - y2) and (x1, y2) in positions and (x2, y1) in positions)))({(x,y)for x in range(len([list(l) for l in grid]))for y in range(len([list(l) for l in grid][0]))if grid[x][y] == "#"}))(open("data/day3/input.txt").read().splitlines())
    )



def part2() -> None:  # 1920
    print((lambda grid: ( lambda positions: len( { tuple( sorted( ( (x1, y1), (x2, y2), (x1 + x2 - x1 + y2 - y1, y1 + y2 - y1 + x1 - x2), (x1 + y2 - y1, y1 + x1 - x2),))) for (x1, y1), (x2, y2) in [(t1, t2) for t1 in positions for t2 in positions] if not (x2 <= x1 and y2 <= y1 or x2 < x1) and ( (x1 + x2 - x1 + y2 - y1, y1 + y2 - y1 + x1 - x2) in positions and (x1 + y2 - y1, y1 + x1 - x2) in positions) }))( { (x, y) for x in range(len(grid)) for y in range(len(grid[0])) if grid[x][y] == "#" }))( [list(l) for l in open("data/day3/input.txt").read().splitlines()]))

if __name__ == "__main__":
    part1()
    part2()
